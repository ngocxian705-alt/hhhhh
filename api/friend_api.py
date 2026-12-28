# @KiraDevX
# @zox_z7
# @YO4RU

import time

import requests
import urllib3
from packets import EnC_AEs, EnC_Uid, xMsGFixinG

# @KiraDevX | @zox_z7 | @YO4RU
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# @KiraDevX | @zox_z7 | @YO4RU
def DeLet_Uid(id , Tok):
    # @KiraDevX | @zox_z7 | @YO4RU
    print(f' Done FuckinG > {id} ')
    url = 'https://clientbp.common.ppmainecoonghj.com/RemoveFriend'
    headers = {
        'X-Unity-Version': '2018.4.11f1',
        'ReleaseVersion': 'OB56',
            'X-GA-SV': str(int(time.time())),
        'Content-Type': 'application/x-www-form-urlencoded',
        'X-GA': 'v1 1',
        'Authorization': f'Bearer {Tok}',
        'Content-Length': '16',
        'User-Agent': 'Dalvik/2.1.0 (Linux; U; Android 7.1.2; ASUS_Z01QD Build/QKQ1.190825.002)',
        'Host': 'clientbp.ggblueshark.com',
        'Connection': 'Keep-Alive',
        'Accept-Encoding': 'gzip'}
    data = bytes.fromhex(EnC_AEs(f"08a7c4839f1e10{EnC_Uid(id , Tp = 'Uid')}"))
    ResPonse = requests.post(url , headers=headers , data=data , verify=False)    
    if ResPonse.status_code == 400 and 'BR_FRIEND_NOT_SAME_REGION' in ResPonse.text:
        return f'[B][C][FF9A00]>> Wrong region: {xMsGFixinG(id)} <<'
    elif ResPonse.status_code == 200:
        return f'[B][C][00E676]>> Deleted: {xMsGFixinG(id)} <<'
    else:
        return '[B][C][FF2E63]>> Error <<'

# @KiraDevX | @zox_z7 | @YO4RU
