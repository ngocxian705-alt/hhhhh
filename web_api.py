# @KiraDevX
# @zox_z7
# @YO4RU
#
# Web API + bảng điều khiển ngoài cho bot TCP.
# - Mở web:      http://<IP-máy-chạy-bot>:8080/
# - Gọi API ngoài: http://<IP-máy-chạy-bot>:8080/api/...
#   Xem danh sách đầy đủ tại GET /api hoặc GET /api/commands
# - Đặt WEB_KEY trong config.py để bảo vệ (thêm ?key=... hoặc header X-API-Key)

import asyncio
import json
import os
import time

from aiohttp import web

from config import WEB_HOST, WEB_PORT, WEB_KEY
from state import state

WEB_KEY = (os.environ.get("WEB_KEY") or WEB_KEY or "").strip()
WEB_PORT = int(os.environ.get("WEB_PORT") or WEB_PORT)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def _now():
    return time.time()


def _to_int(value):
    try:
        return int(str(value).strip())
    except Exception:
        return None


def _pick(params, *names):
    for name in names:
        if name in params and str(params.get(name, "")).strip() != "":
            return str(params.get(name)).strip()
    return ""


class _Data:
    def __init__(self, uid, chat_id, chat_type, msg):
        self.uid = uid
        self.Chat_ID = chat_id
        self.chat_type = chat_type
        self.msg = msg


class _FakeResponse:
    """Giả lập gói chat nhận vào để tái dùng đúng dispatch_command của bot."""

    def __init__(self, uid, chat_id, chat_type, msg):
        self.Data = _Data(uid, chat_id, chat_type, msg)


COMMANDS = [
    {"cmd": "/5", "group": "Team", "args": "uid", "desc": "Tạo team 5 và mời UID"},
    {"cmd": "/6", "group": "Team", "args": "uid", "desc": "Tạo team 6 và mời UID"},
    {"cmd": "/join <code>", "group": "Team", "args": "code", "desc": "Vào team bằng mã"},
    {"cmd": "/exit", "group": "Team", "args": "", "desc": "Rời team hiện tại"},
    {"cmd": "/lag <code>", "group": "Lag", "args": "code", "desc": "Lag x30 vào mã team"},
    {"cmd": "/ghost <code> <name>", "group": "Ghost", "args": "code,name", "desc": "Ghost tên vào team"},
    {"cmd": "/msg <code> <text>", "group": "MSG", "args": "code,text", "desc": "Bắn tin nhắn vào team"},
    {"cmd": "/spm <uid>", "group": "Spam", "args": "uid", "desc": "Bật spam cho UID"},
    {"cmd": "/stp <uid>", "group": "Spam", "args": "uid", "desc": "Tắt spam cho UID"},
    {"cmd": "/info <uid>", "group": "Info", "args": "uid", "desc": "Xem thông tin người chơi"},
    {"cmd": "/check <uid>", "group": "Info", "args": "uid", "desc": "Kiểm tra trạng thái UID"},
    {"cmd": "/bio <uid>", "group": "Bio", "args": "uid", "desc": "Xem bio của UID"},
    {"cmd": "/changebio <uid> <pass> <bio>", "group": "Bio", "args": "uid,pass,bio", "desc": "Đổi bio"},
    {"cmd": "/help", "group": "Khác", "args": "", "desc": "Gửi bảng trợ giúp"},
    {"cmd": "/admin", "group": "Khác", "args": "", "desc": "Gửi thông tin admin"},
]


def _ready_error():
    if not state.key or not state.iv or not state.bot_uid:
        return "Bot chưa đăng nhập xong"
    if state.whisper_writer is None or state.online_writer is None:
        return "Bot chưa kết nối chat/online"
    return None


async def execute_command(text, uid=None, chat_type=None, chat_id=None, src="api"):
    """Chạy 1 lệnh y như gõ trong chat game. Trả về dict kết quả."""
    text = str(text or "").strip()
    if text == "" and src != "welcome":
        return {"ok": False, "error": "Lệnh trống"}
    err = _ready_error()
    if err:
        return {"ok": False, "error": err}

    from commands.dispatch import dispatch_command

    bot_uid = _to_int(state.bot_uid) or 0
    use_uid = _to_int(uid) or bot_uid
    ct = _to_int(chat_type)
    if ct not in (0, 1, 2):
        ct = 1 if state.clan_id else 2
    cid = _to_int(chat_id)
    if cid is None:
        cid = state.clan_id if (ct == 1 and state.clan_id) else use_uid

    response = _FakeResponse(use_uid, cid, ct, text)
    entry = state.push_log("cmd", text if text else "[welcome]", True,
                           src=src, uid=use_uid, chat_type=ct)
    try:
        matched = await dispatch_command(
            response, use_uid, cid, ct, text.lower(), text,
            state.key, state.iv, state.region,
        )
        entry["matched"] = bool(matched)
        return {
            "ok": True,
            "cmd": text,
            "dispatched": bool(matched),
            "uid": use_uid,
            "chat_type": ct,
            "chat_id": cid,
        }
    except Exception as exc:
        entry["ok"] = False
        entry["error"] = str(exc)
        print(f"[API] cmd error: {text!r} -> {exc}")
        return {"ok": False, "error": str(exc), "cmd": text}


# ====================== API HANDLERS ======================

def _auth_ok(request, body=None):
    if not WEB_KEY:
        return True
    key = request.query.get("key") or request.headers.get("X-API-Key") or ""
    auth = request.headers.get("Authorization", "")
    if auth.lower().startswith("bearer "):
        key = auth[7:].strip()
    if not key and isinstance(body, dict):
        key = str(body.get("key") or "")
    return str(key).strip() == WEB_KEY


async def _read_body(request):
    if request.method != "POST":
        return {}
    try:
        raw = await request.read()
        if not raw:
            return {}
        data = json.loads(raw.decode("utf-8"))
        return data if isinstance(data, dict) else {}
    except Exception:
        return {}


def _merged_params(request, body):
    p = {}
    for k, v in request.query.items():
        p[k] = v
    if isinstance(body, dict):
        for k, v in body.items():
            if isinstance(v, (dict, list)):
                continue
            p[k] = v
    return p


def _json(data, status=200):
    return web.json_response(data, status=status)


async def api_index(request):
    endpoints = {
        "GET /api/status": "Trạng thái bot (UID, region, clan, kết nối, spam targets...)",
        "GET /api/commands": "Danh sách lệnh + tham số",
        "GET /api/log?since=<id>": "Nhật ký lệnh + tin nhắn bot gửi ra",
        "ANY /api/command": "Chạy lệnh bất kỳ: ?cmd=/lag 123 hoặc POST JSON {\"cmd\":\"/lag 123\"}",
        "ANY /api/team?type=5&uid=<uid>": "Lệnh /5 hoặc /6 (type=5|6)",
        "ANY /api/join?code=<code>": "Lệnh /join <code>",
        "ANY /api/exit": "Lệnh /exit",
        "ANY /api/lag?code=<code>": "Lệnh /lag <code>",
        "ANY /api/ghost?code=<code>&name=<name>": "Lệnh /ghost <code> <name>",
        "ANY /api/msg?code=<code>&text=<text>": "Lệnh /msg <code> <text>",
        "ANY /api/spm?uid=<uid>": "Lệnh /spm <uid>",
        "ANY /api/stp?uid=<uid>": "Lệnh /stp <uid>",
        "ANY /api/info?uid=<uid>": "Lệnh /info <uid>",
        "ANY /api/check?uid=<uid>": "Lệnh /check <uid>",
        "ANY /api/bio?uid=<uid>": "Lệnh /bio <uid>",
        "ANY /api/changebio?uid=<uid>&pass=<pass>&bio=<bio>": "Lệnh /changebio <uid> <pass> <bio>",
        "ANY /api/help": "Lệnh /help",
        "ANY /api/admin": "Lệnh /admin",
        "ANY /api/welcome": "Gửi tin nhắn chào mừng",
    }
    return _json({
        "ok": True,
        "name": "TCP VIP Control API",
        "time": _now(),
        "auth": "Thêm ?key=<WEB_KEY> hoặc header X-API-Key nếu đã đặt WEB_KEY" if WEB_KEY else "Không cần khóa",
        "endpoints": endpoints,
    })


async def api_commands(request):
    return _json({"ok": True, "commands": COMMANDS})


async def api_status(request):
    active_spm = []
    for u, t in list(state.spm_tasks.items()):
        try:
            if not t.done():
                active_spm.append(str(u))
        except Exception:
            pass
    bot_uid = _to_int(state.bot_uid)
    return _json({
        "ok": True,
        "time": _now(),
        "bot_uid": bot_uid,
        "region": state.region,
        "clan_id": state.clan_id,
        "logged_in": bool(state.key and state.iv),
        "chat_connected": state.whisper_writer is not None,
        "online_connected": state.online_writer is not None,
        "ready": _ready_error() is None,
        "spam_targets": sorted(str(x) for x in state.spam_targets),
        "spm_active": active_spm,
        "key_required": bool(WEB_KEY),
        "log_seq": state.log_seq,
    })


async def api_log(request):
    since = _to_int(request.query.get("since")) or 0
    items = []
    for entry in list(state.logs):
        if entry.get("id", 0) > since:
            items.append(dict(entry))
    last_id = items[-1]["id"] if items else since
    return _json({"ok": True, "items": items[-150:], "last_id": last_id, "log_seq": state.log_seq})


def _make_builder(kind):
    """Trả về hàm (params) -> dict {cmd, uid?, error?} cho từng endpoint."""

    def team(p):
        typ = _pick(p, "type", "team", "team_type", "kind") or "5"
        typ = typ.lower().replace("team", "").replace("v", "").strip()
        cmd = "/6" if "6" in typ else "/5"
        return {"cmd": cmd, "uid": _pick(p, "uid", "player", "player_uid")}

    def need_cmd(name):
        def _b(p):
            rest = _pick(p, name)
            if not rest:
                return {"error": "Thiếu tham số: " + name}
            return {"cmd": rest}
        return _b

    def lag(p):
        code = _pick(p, "code", "teamcode", "team_code", "squad", "id")
        if not code:
            return {"error": "Thiếu tham số: code"}
        return {"cmd": f"/lag {code}"}

    def join(p):
        code = _pick(p, "code", "teamcode", "team_code", "squad", "id")
        if not code:
            return {"error": "Thiếu tham số: code"}
        return {"cmd": f"/join {code}"}

    def ghost(p):
        code = _pick(p, "code", "teamcode", "team_code", "squad")
        name = _pick(p, "name", "ten", "nick")
        if not code or not name:
            return {"error": "Thiếu tham số: code và name"}
        return {"cmd": f"/ghost {code} {name}"}

    def msg(p):
        code = _pick(p, "code", "teamcode", "team_code", "squad")
        text = _pick(p, "text", "message", "msg", "noidung")
        if not code or not text:
            return {"error": "Thiếu tham số: code và text"}
        return {"cmd": f"/msg {code} {text}"}

    def spm(p):
        uid = _pick(p, "uid", "player", "player_uid", "id")
        if not uid:
            return {"error": "Thiếu tham số: uid"}
        return {"cmd": f"/spm {uid}"}

    def stp(p):
        uid = _pick(p, "uid", "player", "player_uid", "id")
        if not uid:
            return {"error": "Thiếu tham số: uid"}
        return {"cmd": f"/stp {uid}"}

    def info(p):
        uid = _pick(p, "uid", "player", "player_uid", "id")
        if not uid:
            return {"error": "Thiếu tham số: uid"}
        return {"cmd": f"/info {uid}"}

    def check(p):
        uid = _pick(p, "uid", "player", "player_uid", "id")
        if not uid:
            return {"error": "Thiếu tham số: uid"}
        return {"cmd": f"/check {uid}"}

    def bio(p):
        uid = _pick(p, "uid", "player", "player_uid", "id")
        if not uid:
            return {"error": "Thiếu tham số: uid"}
        return {"cmd": f"/bio {uid}"}

    def changebio(p):
        uid = _pick(p, "uid", "player", "player_uid", "id")
        pw = _pick(p, "pass", "password", "pw")
        bio_text = _pick(p, "bio", "text", "noidung")
        if not uid or not pw or not bio_text:
            return {"error": "Thiếu tham số: uid, pass, bio"}
        return {"cmd": f"/changebio {uid} {pw} {bio_text}"}

    def exit_(p):
        return {"cmd": "/exit"}

    def help_(p):
        return {"cmd": "/help"}

    def admin(p):
        return {"cmd": "/admin"}

    def welcome(p):
        return {"cmd": "", "src": "welcome"}

    def any_cmd(p):
        cmd = _pick(p, "cmd", "command", "lenh", "text")
        if not cmd:
            return {"error": "Thiếu tham số: cmd"}
        return {"cmd": cmd}

    table = {
        "team": team,
        "lag": lag,
        "join": join,
        "ghost": ghost,
        "msg": msg,
        "spm": spm,
        "stp": stp,
        "info": info,
        "check": check,
        "bio": bio,
        "changebio": changebio,
        "exit": exit_,
        "help": help_,
        "admin": admin,
        "welcome": welcome,
        "command": any_cmd,
    }
    return table[kind]


async def _handle(request, kind, extra=None):
    builder = _make_builder(kind)
    body = await _read_body(request)
    if not _auth_ok(request, body):
        return _json({"ok": False, "error": "Sai khóa truy cập (key)"}, 401)
    p = _merged_params(request, body)
    if extra:
        p.update(extra)
    info = builder(p)
    if info.get("error"):
        return _json({"ok": False, "error": info["error"]}, 400)
    info["uid"] = info.get("uid") or _pick(p, "uid", "player", "player_uid")
    info["chat_type"] = _pick(p, "chat_type", "chattype")
    info["chat_id"] = _pick(p, "chat_id", "chatid")
    info["wait"] = _pick(p, "wait", "sync")
    info["src"] = info.get("src") or "api"

    wait = str(info.get("wait", "")).lower() in ("1", "true", "yes")
    is_welcome = (info.get("src") == "welcome")

    err = _ready_error()
    if err:
        return _json({"ok": False, "error": err, "cmd": info.get("cmd", "")}, 503)

    cmd_text = "" if is_welcome else info.get("cmd", "")
    if wait:
        res = await execute_command(cmd_text, uid=info.get("uid"),
                                    chat_type=info.get("chat_type"),
                                    chat_id=info.get("chat_id"), src=info.get("src", "api"))
        return _json(res, 200 if res.get("ok") else 503)

    async def _runner():
        res = await execute_command(cmd_text, uid=info.get("uid"),
                                    chat_type=info.get("chat_type"),
                                    chat_id=info.get("chat_id"), src=info.get("src", "api"))
        if not res.get("ok"):
            state.push_log("sys", f"LỖI {cmd_text or '[welcome]'}: {res.get('error', '')}", False, src="api")
        return res

    asyncio.get_running_loop().create_task(_runner())
    return _json({"ok": True, "queued": True, "cmd": cmd_text if cmd_text else "[welcome]"})


def _make_handler(kind):
    async def handler(request):
        return await _handle(request, kind)
    return handler


# ====================== WEB UI ======================

def _load_web_html():
    path = os.path.join(BASE_DIR, "web_ui.html")
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except Exception:
        return "<html><body><h2>Web UI thiếu file web_ui.html</h2></body></html>"


async def web_index(request):
    return web.Response(text=_load_web_html(), content_type="text/html", charset="utf-8")


@web.middleware
async def _cors_middleware(request, handler):
    if request.method == "OPTIONS":
        resp = web.Response(status=204)
    else:
        try:
            resp = await handler(request)
        except web.HTTPException as exc:
            resp = exc
    resp.headers["Access-Control-Allow-Origin"] = "*"
    resp.headers["Access-Control-Allow-Headers"] = "Content-Type, X-API-Key, Authorization"
    resp.headers["Access-Control-Allow-Methods"] = "GET, POST, OPTIONS"
    return resp


def build_app():
    app = web.Application(middlewares=[_cors_middleware])
    app.router.add_get("/", web_index)
    app.router.add_get("/index.html", web_index)
    app.router.add_get("/api", api_index)
    app.router.add_get("/api/status", api_status)
    app.router.add_get("/api/commands", api_commands)
    app.router.add_get("/api/log", api_log)
    for kind in ("command", "team", "lag", "join", "ghost", "msg", "spm", "stp",
                 "info", "check", "bio", "changebio", "exit", "help", "admin", "welcome"):
        app.router.add_route("*", f"/api/{kind}", _make_handler(kind))
    app.router.add_route("*", "/api/cmd", _make_handler("command"))
    # alias nhanh: /api/team5, /api/team6
    async def _team_alias(request):
        typ = "6" if "team6" in request.path else "5"
        return await _handle(request, "team", {"type": typ})
    app.router.add_route("*", "/api/team5", _team_alias)
    app.router.add_route("*", "/api/team6", _team_alias)
    return app


async def start_web_api(host=None, port=None):
    h = host or WEB_HOST
    p = int(port or WEB_PORT)
    app = build_app()
    runner = web.AppRunner(app)
    await runner.setup()
    site = web.TCPSite(runner, h, p)
    try:
        await site.start()
        print(f"[WEB] Bảng điều khiển + API: http://{h}:{p}  (API list: /api)")
        if WEB_KEY:
            print("[WEB] Đã bật khóa truy cập WEB_KEY")
    except OSError as exc:
        print(f"[WEB] Không mở được cổng {p}: {exc}")
        return None
    return runner
