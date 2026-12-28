# @KiraDevX
# @zox_z7
# @YO4RU

from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from config import AES_IV as Iv, AES_KEY as Key

# @KiraDevX | @zox_z7 | @YO4RU
async def EnC_AEs(HeX):
    # @KiraDevX | @zox_z7 | @YO4RU
    cipher = AES.new(Key , AES.MODE_CBC , Iv)
    return cipher.encrypt(pad(bytes.fromhex(HeX), AES.block_size)).hex()

# @KiraDevX | @zox_z7 | @YO4RU
async def DEc_AEs(HeX):
    # @KiraDevX | @zox_z7 | @YO4RU
    cipher = AES.new(Key , AES.MODE_CBC , Iv)
    return unpad(cipher.decrypt(bytes.fromhex(HeX)), AES.block_size).hex()

# @KiraDevX | @zox_z7 | @YO4RU
async def EnC_PacKeT(HeX , K , V): 
    # @KiraDevX | @zox_z7 | @YO4RU
    return AES.new(K , AES.MODE_CBC , V).encrypt(pad(bytes.fromhex(HeX) ,16)).hex()

# @KiraDevX | @zox_z7 | @YO4RU
async def DEc_PacKeT(HeX , K , V):
    # @KiraDevX | @zox_z7 | @YO4RU
    return unpad(AES.new(K , AES.MODE_CBC , V).decrypt(bytes.fromhex(HeX)) , 16).hex()

# @KiraDevX | @zox_z7 | @YO4RU
