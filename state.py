# @KiraDevX
# @zox_z7
# @YO4RU

import json
import os
import time
from collections import deque

# @KiraDevX | @zox_z7 | @YO4RU
SPAM_TARGETS_FILE = "spam_targets.json"
# @KiraDevX | @zox_z7 | @YO4RU
LIKE_LIMIT_FILE = "like_limit.json"
# @KiraDevX | @zox_z7 | @YO4RU
SPAM_INTERVAL = 0.5


# @KiraDevX | @zox_z7 | @YO4RU
class BotState:
    # @KiraDevX | @zox_z7 | @YO4RU
    def __init__(self):
        # @KiraDevX | @zox_z7 | @YO4RU
        self.online_writer = None
        self.whisper_writer = None
        self.spam_room = False
        self.spammer_uid = None
        self.spam_chat_id = None
        self.spam_uid = None
        self.Spy = False
        self.Chat_Leave = False
        self.evo_cycle_running = False
        self.evo_cycle_task = None
        if os.path.exists(SPAM_TARGETS_FILE):
            with open(SPAM_TARGETS_FILE, "r") as f:
                self.spam_targets = set(json.load(f))
        else:
            self.spam_targets = set()
        self.spam_task = None
        self.spam_running = False
        self.bot_uid = None
        self.pending_ghost_future = None
        self.ghost_team_id = None
        self.ghost_squad_code = None
        self.spm_tasks = {}
        if os.path.exists(LIKE_LIMIT_FILE):
            with open(LIKE_LIMIT_FILE, "r") as f:
                self.like_limit = json.load(f)
        else:
            self.like_limit = {}
        self.admin_uid = "admin_id"
        self.ToKen = None
        self.region = None
        # --- Web API / điều khiển ngoài ---
        self.key = None
        self.iv = None
        self.clan_id = None
        self.log_seq = 0
        self.logs = deque(maxlen=300)

    def push_log(self, kind, text, ok=True, **extra):
        # kind: "cmd" | "out" | "sys"
        self.log_seq += 1
        entry = {
            "id": self.log_seq,
            "t": time.time(),
            "type": kind,
            "text": str(text),
            "ok": bool(ok),
        }
        entry.update(extra)
        self.logs.append(entry)
        return entry


# @KiraDevX | @zox_z7 | @YO4RU
state = BotState()

# @KiraDevX | @zox_z7 | @YO4RU
