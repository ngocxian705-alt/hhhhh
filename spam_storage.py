# @KiraDevX
# @zox_z7
# @YO4RU

import json
import os
from state import SPAM_TARGETS_FILE, state

# @KiraDevX | @zox_z7 | @YO4RU
def load_spam_targets():
    # @KiraDevX | @zox_z7 | @YO4RU
    if os.path.exists(SPAM_TARGETS_FILE):
        with open(SPAM_TARGETS_FILE, "r") as f:
            return set(json.load(f))
    return set()

# @KiraDevX | @zox_z7 | @YO4RU
def save_spam_targets():
    # @KiraDevX | @zox_z7 | @YO4RU
    with open(SPAM_TARGETS_FILE, "w") as f:
        json.dump(list(state.spam_targets), f)

# @KiraDevX | @zox_z7 | @YO4RU
