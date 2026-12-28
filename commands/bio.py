# @KiraDevX
# @zox_z7
# @YO4RU

import asyncio
from messaging import SEndMsG, SEndPacKeT, _run_api
from state import state
from api.bio import GeT_Bio, SeT_Bio

# @KiraDevX | @zox_z7 | @YO4RU
async def handle_changebio(response, uid, chat_id, XX, inPuTMsG, inPuTMsGRaw, key, iv, region):
    # @KiraDevX | @zox_z7 | @YO4RU
    if (inPuTMsG.strip() == '/changebio' or inPuTMsG.startswith('/changebio ')):
        parts = inPuTMsGRaw.strip().split(None, 3)
        if len(parts) >= 4 and parts[1].isdigit():
            try:
                reply = await _run_api(SeT_Bio, parts[1], parts[2], parts[3].strip())
            except Exception as e:
                print(f'Bio command error: {e}')
                reply = '[B][C][FF2E63]>> Bio failed <<'
        else:
            reply = f"[B][C][B388FF]Use: /changebio <uid> <pass> <bio>"
        P = await SEndMsG(response.Data.chat_type, reply, uid, chat_id, key, iv)
        await SEndPacKeT(state.whisper_writer, state.online_writer, 'ChaT', P)
        return True
    return False

# @KiraDevX | @zox_z7 | @YO4RU
async def handle_bio(response, uid, chat_id, XX, inPuTMsG, inPuTMsGRaw, key, iv, region):
    # @KiraDevX | @zox_z7 | @YO4RU
    if (inPuTMsG.strip() == '/bio' or inPuTMsG.startswith('/bio ')):
        parts = inPuTMsG.strip().split()
        if len(parts) >= 2 and parts[1].isdigit():
            try:
                reply = await _run_api(GeT_Bio, parts[1])
            except Exception as e:
                print(f'Bio command error: {e}')
                reply = '[B][C][FF2E63]>> Bio failed <<'
        else:
            reply = f"[B][C][69F0AE]Use: /bio <uid>"
        P = await SEndMsG(response.Data.chat_type, reply, uid, chat_id, key, iv)
        await SEndPacKeT(state.whisper_writer, state.online_writer, 'ChaT', P)
        return True
    return False

# @KiraDevX | @zox_z7 | @YO4RU
