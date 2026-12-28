# @KiraDevX
# @zox_z7
# @YO4RU

import asyncio
from config import TCP_KEEPALIVE_SEC

# @KiraDevX | @zox_z7 | @YO4RU
async def _keep_alive(writer):
    # @KiraDevX | @zox_z7 | @YO4RU
    try:
        while True:
            await asyncio.sleep(TCP_KEEPALIVE_SEC)
            writer.write(bytes.fromhex('0215'))
            await writer.drain()
    except Exception:
        pass

# @KiraDevX | @zox_z7 | @YO4RU
