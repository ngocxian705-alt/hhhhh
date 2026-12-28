# @KiraDevX
# @zox_z7
# @YO4RU

import ssl

import aiohttp
from config import *
from crypto import aes_encrypt

# @KiraDevX | @zox_z7 | @YO4RU
async def MajorLogin(payload):
    # @KiraDevX | @zox_z7 | @YO4RU
    url = "https://loginbp.ppmainecoonghj.com/MajorLogin"
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    headers = refresh_headers(dict(Hr))
    headers['Host'] = 'loginbp.ppmainecoonghj.com'
    async with aiohttp.ClientSession() as session:
        async with session.post(url, data=payload, headers=headers, ssl=ssl_context) as response:
            if response.status == 200: return await response.read()
            return None

# @KiraDevX | @zox_z7 | @YO4RU
async def GetLoginData(base_url, payload, token):
    # @KiraDevX | @zox_z7 | @YO4RU
    url = f"{base_url}/GetLoginData"
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    headers = refresh_headers(dict(Hr))
    headers['Authorization'] = f"Bearer {token}"
    headers['Host'] = 'clientbp.ppmainecoonghj.com'
    async with aiohttp.ClientSession() as session:
        async with session.post(url, data=payload, headers=headers, ssl=ssl_context) as response:
            if response.status == 200: return await response.read()
            return None

# @KiraDevX | @zox_z7 | @YO4RU
async def PingLogin():
    # @KiraDevX | @zox_z7 | @YO4RU
    try:
        data = await aes_encrypt(b"", AES_KEY, AES_IV)
        headers = refresh_headers(dict(Hr))
        headers['Host'] = 'loginbp.ppmainecoonghj.com'
        headers['Authorization'] = 'Bearer'
        ssl_context = ssl.create_default_context()
        ssl_context.check_hostname = False
        ssl_context.verify_mode = ssl.CERT_NONE
        async with aiohttp.ClientSession() as session:
            await session.post(f"{LOGIN_URL}/Ping", data=data, headers=headers, ssl=ssl_context)
    except Exception:
        pass

# @KiraDevX | @zox_z7 | @YO4RU
