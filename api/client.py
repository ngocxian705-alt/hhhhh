# @KiraDevX
# @zox_z7
# @YO4RU

from datetime import datetime

import requests

# @KiraDevX | @zox_z7 | @YO4RU
def _api_get_json(url, params=None):
    # @KiraDevX | @zox_z7 | @YO4RU
    try:
        response = requests.get(url, params=params, timeout=20)
        try:
            data = response.json()
        except Exception:
            data = {}
        if not isinstance(data, dict):
            data = {}
        return response.status_code, data
    except Exception:
        return 0, {}

# @KiraDevX | @zox_z7 | @YO4RU
def _fmt_ts(value):
    # @KiraDevX | @zox_z7 | @YO4RU
    try:
        ts = int(value)
        if ts > 0:
            return datetime.fromtimestamp(ts).strftime("%I:%M %p - %d/%m/%y")
    except Exception:
        pass
    return "-"

# @KiraDevX | @zox_z7 | @YO4RU
