# @KiraDevX
# @zox_z7
# @YO4RU

import aiohttp
import RemoveFriend_Req_pb2
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad
from crypto import Encrypt_ID
from state import state

# @KiraDevX | @zox_z7 | @YO4RU
async def send_friend_request(target_uid, token, region):
    # @KiraDevX | @zox_z7 | @YO4RU
    try:
        encrypted_id = Encrypt_ID(target_uid)
        payload = f"08a7c4839f1e10{encrypted_id}1801"
        
        plain_text = bytes.fromhex(payload)
        key_bytes = bytes([89, 103, 38, 116, 99, 37, 68, 69, 117, 104, 54, 37, 90, 99, 94, 56])
        iv_bytes = bytes([54, 111, 121, 90, 68, 114, 50, 50, 69, 51, 121, 99, 104, 106, 77, 37])
        cipher = AES.new(key_bytes, AES.MODE_CBC, iv_bytes)
        encrypted_payload = cipher.encrypt(pad(plain_text, AES.block_size)).hex()
        
        url = "https://clientbp.ppmainecoonghj.com/RequestAddingFriend"
        headers = {
            "Authorization": f"Bearer {token}",
            "X-Unity-Version": "2018.4.11f1",
            "X-GA": "v1 1",
            "ReleaseVersion": "OB56",
            "Content-Type": "application/x-www-form-urlencoded",
            "User-Agent": "Dalvik/2.1.0 (Linux; Android 9)"
        }
        
        async with aiohttp.ClientSession() as session:
            async with session.post(url, headers=headers, data=bytes.fromhex(encrypted_payload), ssl=False) as response:
                if response.status == 200:
                    return True, "DoNe SenD"
                else:
                    return False, f"Failed: {response.status}"
    except Exception as e:
        return False, f"Error: {str(e)}"

# @KiraDevX | @zox_z7 | @YO4RU
async def remove_friend(target_uid, token, region):
    # @KiraDevX | @zox_z7 | @YO4RU
    try:
        msg = RemoveFriend_Req_pb2.RemoveFriend()
        msg.AuthorUid = int(state.admin_uid)
        msg.TargetUid = int(target_uid)
        
        proto_bytes = msg.SerializeToString()
        
        key_bytes = bytes([89, 103, 38, 116, 99, 37, 68, 69, 117, 104, 54, 37, 90, 99, 94, 56])
        iv_bytes = bytes([54, 111, 121, 90, 68, 114, 50, 50, 69, 51, 121, 99, 104, 106, 77, 37])
        cipher = AES.new(key_bytes, AES.MODE_CBC, iv_bytes)
        encrypted_bytes = cipher.encrypt(pad(proto_bytes, AES.block_size))
        
        url = "https://clientbp.ppmainecoonghj.com/RemoveFriend"
        headers = {
            'Authorization': f"Bearer {token}",
            'User-Agent': "Dalvik/2.1.0 (Linux; Android 9)",
            'Content-Type': "application/x-www-form-urlencoded",
            'X-Unity-Version': "2018.4.11f1",
            'X-GA': "v1 1",
            'ReleaseVersion': "OB56"
        }
        
        async with aiohttp.ClientSession() as session:
            async with session.post(url, data=encrypted_bytes, headers=headers, ssl=False) as response:
                if response.status == 200:
                    return True, "DoNe ReMoVe"
                else:
                    return False, f"Failed: {response.status}"
    except Exception as e:
        return False, f"Error: {str(e)}"

# @KiraDevX | @zox_z7 | @YO4RU
