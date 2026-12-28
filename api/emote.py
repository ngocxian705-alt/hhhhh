# @KiraDevX
# @zox_z7
# @YO4RU

import time

import requests

# @KiraDevX | @zox_z7 | @YO4RU
def equie_emote(JWT,url):
    # @KiraDevX | @zox_z7 | @YO4RU
    url = f"{url}/ChooseEmote"

    headers = {
        "Accept-Encoding": "gzip",
        "Authorization": f"Bearer {JWT}",
        "Connection": "Keep-Alive",
        "Content-Type": "application/x-www-form-urlencoded",
        "Expect": "100-continue",
                                            
        "ReleaseVersion": "OB56",
            "X-GA-SV": str(int(time.time())),
        "User-Agent": "Dalvik/2.1.0 (Linux; U; Android 9; G011A Build/PI)",
        "X-GA": "v1 1",
        "X-Unity-Version": "2018.4.11f1",
    }

    data = bytes.fromhex("CA F6 83 22 2A 25 C7 BE FE B5 1F 59 54 4D B3 13")

    requests.post(url, headers=headers, data=data)

# @KiraDevX | @zox_z7 | @YO4RU
