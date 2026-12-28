# @KiraDevX
# @zox_z7
# @YO4RU

from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from config import AES_IV, AES_KEY

# @KiraDevX | @zox_z7 | @YO4RU
async def aes_encrypt(payload: bytes, key: bytes, iv: bytes) -> bytes:
    # @KiraDevX | @zox_z7 | @YO4RU
    return AES.new(key, AES.MODE_CBC, iv).encrypt(pad(payload, AES.block_size))

# @KiraDevX | @zox_z7 | @YO4RU
def aes_encrypt_sync(payload: bytes, key: bytes, iv: bytes) -> bytes:
    # @KiraDevX | @zox_z7 | @YO4RU
    return AES.new(key, AES.MODE_CBC, iv).encrypt(pad(payload, AES.block_size))

# @KiraDevX | @zox_z7 | @YO4RU
def encrypt_packet(plain_text):
    # @KiraDevX | @zox_z7 | @YO4RU
    plain_text = bytes.fromhex(plain_text)
    key = AES_KEY
    iv = AES_IV
    cipher = AES.new(key, AES.MODE_CBC, iv)
    cipher_text = cipher.encrypt(pad(plain_text, AES.block_size))
    return cipher_text.hex()

# @KiraDevX | @zox_z7 | @YO4RU
def decrypt_packet(packet):
    # @KiraDevX | @zox_z7 | @YO4RU
    packet = bytes.fromhex(packet)
    key = AES_KEY
    iv = AES_IV
    cipher = AES.new(key, AES.MODE_CBC, iv)
    plain_text = unpad(cipher.decrypt(packet), AES.block_size)
    return plain_text.hex()

# @KiraDevX | @zox_z7 | @YO4RU
def decrypt_api(cipher_text):
    # @KiraDevX | @zox_z7 | @YO4RU
    key = AES_KEY
    iv = AES_IV
    cipher = AES.new(key, AES.MODE_CBC, iv)
    plain_text = unpad(cipher.decrypt(bytes.fromhex(cipher_text)), AES.block_size)
    return plain_text.hex()

# @KiraDevX | @zox_z7 | @YO4RU
def encrypt_api(plain_text):
    # @KiraDevX | @zox_z7 | @YO4RU
    plain_text = bytes.fromhex(plain_text)
    key = AES_KEY
    iv = AES_IV
    cipher = AES.new(key, AES.MODE_CBC, iv)
    cipher_text = cipher.encrypt(pad(plain_text, AES.block_size))
    return cipher_text.hex()

# @KiraDevX | @zox_z7 | @YO4RU
