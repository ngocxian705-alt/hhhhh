# @KiraDevX
# @zox_z7
# @YO4RU

import random
import time
from packets import EnC_PacKeT

# @KiraDevX | @zox_z7 | @YO4RU
async def xAuThSTarTuP(TarGeT, token, timestamp, key, iv, chat=False):
    # @KiraDevX | @zox_z7 | @YO4RU
    account_hex = f"{int(TarGeT):016x}"
    timestamp_hex = f"{int(timestamp):08x}"
    encrypted_packet = await EnC_PacKeT(token.encode().hex(), key, iv)
    encrypted_packet_length = f"{len(encrypted_packet) // 2:08x}"
    prefix = f"{random.randint(101, 149):02x}15"
    if chat:
        return f"{prefix}{account_hex}{timestamp_hex}{encrypted_packet_length}{encrypted_packet}"
    ts2 = int(time.time())
    return f"{prefix}{account_hex}{timestamp_hex}00000000{ts2:08x}{encrypted_packet_length}{encrypted_packet}"

# @KiraDevX | @zox_z7 | @YO4RU
