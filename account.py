# @KiraDevX
# @zox_z7
# @YO4RU

import os
from config import ACCOUNTS_FILE

# @KiraDevX | @zox_z7 | @YO4RU
def load_account():
    # @KiraDevX | @zox_z7 | @YO4RU
    account_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), ACCOUNTS_FILE)
    try:
        with open(account_path, "r", encoding="utf-8") as account_file:
            for line in account_file:
                line = line.strip()
                if not line:
                    continue
                if ":" not in line:
                    break
                uid, password = line.split(":", 1)
                uid = uid.strip()
                password = password.strip()
                if uid and password and uid != "UID" and password != "password":
                    return uid, password
                break
    except OSError:
        pass
    print("Put your account in account.txt as UID:password (one line), then run again.")
    return None

# @KiraDevX | @zox_z7 | @YO4RU
