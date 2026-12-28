# @KiraDevX
# @zox_z7
# @YO4RU

from config import CLIENT_VERSION
from payload.builders import build_getlogindata_payload, build_majorlogin_payload
from payload.device import get_device_for_account

# @KiraDevX | @zox_z7 | @YO4RU
async def EncRypTMajoRLoGin(open_id, access_token, platform_id):
    # @KiraDevX | @zox_z7 | @YO4RU
    device_info = get_device_for_account(open_id)
    return await build_majorlogin_payload(open_id, access_token, platform_id, CLIENT_VERSION, device_info)

# @KiraDevX | @zox_z7 | @YO4RU
async def EncRypTGetLoginData(open_id, access_token, platform_id):
    # @KiraDevX | @zox_z7 | @YO4RU
    device_info = get_device_for_account(open_id)
    return await build_getlogindata_payload(open_id, access_token, platform_id, CLIENT_VERSION, device_info)

# @KiraDevX | @zox_z7 | @YO4RU
