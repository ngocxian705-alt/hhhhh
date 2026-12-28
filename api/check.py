# @KiraDevX
# @zox_z7
# @YO4RU

from api.client import _api_get_json
from config import CHECK_API_URL

# @KiraDevX | @zox_z7 | @YO4RU
def ChEck_Ban(uid):
    # @KiraDevX | @zox_z7 | @YO4RU
    status, data = _api_get_json(f"{CHECK_API_URL}/check", params={"uid": uid})
    if status not in (200, 201) or "banned" not in data:
        return '[B][C][FF9A00]>> Check failed <<'
    return '[B][C][FF2E63]Banned' if data.get("banned") else '[B][C][00E5A0]Not Banned'

# @KiraDevX | @zox_z7 | @YO4RU
def ChEck_The_Uid(id):
    # @KiraDevX | @zox_z7 | @YO4RU
    return ChEck_Ban(id)

# @KiraDevX | @zox_z7 | @YO4RU
