# @KiraDevX
# @zox_z7
# @YO4RU

from api.client import _api_get_json, _fmt_ts
from config import INFO_API_URL
from packets import xMsGFixinG

# @KiraDevX | @zox_z7 | @YO4RU
def GeT_Name(uid , Token=None):
    # @KiraDevX | @zox_z7 | @YO4RU
    status, data = _api_get_json(f"{INFO_API_URL}/{uid}")
    basic_list = data.get("basicinfo") or []
    if status in (200, 201) and basic_list:
        return basic_list[0].get("username", "") or ""
    return ''


# @KiraDevX | @zox_z7 | @YO4RU
def _clean_text(value):
    # @KiraDevX | @zox_z7 | @YO4RU
    import unicodedata
    text = str(value or '')
    cleaned = ''.join(ch for ch in text if ch not in '\ufe0f\u200d' and not unicodedata.category(ch).startswith(('S', 'C')))
    return ' '.join(cleaned.split()).strip() or '-'

# @KiraDevX | @zox_z7 | @YO4RU
def GeT_PLayer_InFo(uid , Token=None):
    # @KiraDevX | @zox_z7 | @YO4RU
    from datetime import datetime as _dt
    status, data = _api_get_json(f"{INFO_API_URL}/{uid}")
    basic_list = data.get("basicinfo") or []
    if status not in (200, 201) or not basic_list:
        return ['[B][C][FFD700]Info failed']
    basic = basic_list[0]
    name = _clean_text(basic.get('username', ''))
    level = basic.get('level', 0)
    region = _clean_text(basic.get('region', ''))
    likes = basic.get('likes', 0)
    def build1(name_text, with_likes=True):
        # @KiraDevX | @zox_z7 | @YO4RU
        lines = [f"[B][C][90EE90]Name : {name_text}", f"Level : {level} Server : {region}"]
        if with_likes:
            lines.append(f"Likes : {likes}")
        return chr(10).join(lines)
    msg1 = build1(name)
    while len(msg1) > 80 and len(name) > 1:
        name = name[:-1]
        msg1 = build1(name)
    if len(msg1) > 80:
        msg1 = build1(name, with_likes=False)
    while len(msg1) > 80 and len(name) > 1:
        name = name[:-1]
        msg1 = build1(name, with_likes=False)
    def fmt_full(value):
        # @KiraDevX | @zox_z7 | @YO4RU
        try:
            ts = int(value)
            if ts > 0:
                d = _dt.fromtimestamp(ts)
                return d.strftime("%d/%m/%Y"), d.strftime("%I:%M %p")
        except Exception:
            pass
        return "-", "-"
    return [msg1[:80]]


