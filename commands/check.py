# @KiraDevX
# @zox_z7
# @YO4RU

import asyncio
from messaging import SEndMsG, SEndPacKeT, _run_api
from state import state
from api.check import ChEck_Ban

# @KiraDevX | @zox_z7 | @YO4RU
async def handle_check(response, uid, chat_id, XX, inPuTMsG, inPuTMsGRaw, key, iv, region):
    # @KiraDevX | @zox_z7 | @YO4RU
    if (inPuTMsG.strip() == '/check' or inPuTMsG.startswith('/check ')):
        parts = inPuTMsG.strip().split()
        if len(parts) >= 2 and parts[1].isdigit():
            try:
                reply = await _run_api(ChEck_Ban, parts[1])
            except Exception as e:
                print(f'Check command error: {e}')
                reply = '[B][C][FF2E63]>> Check failed <<'
        else:
            reply = f"[B][C][FF4081]Use: /check <uid>"
        P = await SEndMsG(response.Data.chat_type, reply, uid, chat_id, key, iv)
        await SEndPacKeT(state.whisper_writer, state.online_writer, 'ChaT', P)
        return True
    return False

# @KiraDevX | @zox_z7 | @YO4RU
