# @KiraDevX
# @zox_z7
# @YO4RU

from api.client import _api_get_json
from config import BIO_API_URL, INFO_API_URL

# @KiraDevX | @zox_z7 | @YO4RU
def GeT_Bio(uid):
    # @KiraDevX | @zox_z7 | @YO4RU
    status, data = _api_get_json(f"{INFO_API_URL}/{uid}")
    basic_list = data.get("basicinfo") or []
    if status not in (200, 201) or not basic_list:
        return '[B][C][FF2E63]>> Bio failed <<'
    bio = basic_list[0].get('bio', '') or '-'
    return f"[B][C][00E5A0]Bio: [FFFFFF]{bio}"

# @KiraDevX | @zox_z7 | @YO4RU
def SeT_Bio(uid, password, bio):
    # @KiraDevX | @zox_z7 | @YO4RU
    status, data = _api_get_json(f"{BIO_API_URL}/set_bio", params={"uid": uid, "password": password, "bio": bio})
    if status in (200, 201) and data.get("status") == "success":
        return f"[B][C][00E676]>> Bio updated <<\n[B][C][FFFFFF]{bio}"
    reason = data.get("reason") or data.get("error") or data.get("message") or "Bio Update Failed"
    return f"[B][C][FF4081]>> Bio failed <<\n[B][C][FFFFFF]{reason}"

# @KiraDevX | @zox_z7 | @YO4RU
