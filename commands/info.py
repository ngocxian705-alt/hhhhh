# @KiraDevX
# @zox_z7
# @YO4RU

import asyncio
from messaging import SEndMsG, SEndPacKeT, _run_api
from state import state
from api.info import GeT_PLayer_InFo

# @KiraDevX | @zox_z7 | @YO4RU
async def handle_info(response, uid, chat_id, XX, inPuTMsG, inPuTMsGRaw, key, iv, region):
    # @KiraDevX | @zox_z7 | @YO4RU
    if (inPuTMsG.strip() == '/info' or inPuTMsG.startswith('/info ')):
        parts = inPuTMsG.strip().split()
        if len(parts) >= 2 and parts[1].isdigit():
            try:
                reply = await _run_api(GeT_PLayer_InFo, parts[1], state.ToKen)
            except Exception as e:
                print(f'Info command error: {e}')
                reply = '[B][C][FF2E63]>> Info failed <<'
        else:
            reply = f"[B][C][40C4FF]Use: /info <uid>"
        _parts = reply if isinstance(reply, list) else [reply]
        for _i, _part in enumerate(_parts, 1):
            try:
                P = await SEndMsG(response.Data.chat_type, _part, uid, chat_id, key, iv)
                await SEndPacKeT(state.whisper_writer, state.online_writer, 'ChaT', P)
            except Exception:
                pass
            if _i < len(_parts):
                await asyncio.sleep(2)
        return True
    return False


# @KiraDevX | @zox_z7 | @YO4RU
