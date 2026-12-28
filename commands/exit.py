# @KiraDevX
# @zox_z7
# @YO4RU

from messaging import SEndMsG, SEndPacKeT
from state import state
from packets import ExiT

# @KiraDevX | @zox_z7 | @YO4RU
async def handle_exit(response, uid, chat_id, XX, inPuTMsG, inPuTMsGRaw, key, iv, region):
    # @KiraDevX | @zox_z7 | @YO4RU
    if inPuTMsG.startswith('/exit'):
        leave = await ExiT(uid, key, iv)
        await SEndPacKeT(state.whisper_writer, state.online_writer, 'OnLine', leave)
        success_msg = f"[B][C][3EC1D3]>> Left the squad <<"
        P = await SEndMsG(response.Data.chat_type, success_msg, uid, chat_id, key, iv)
        await SEndPacKeT(state.whisper_writer, state.online_writer, 'ChaT', P)
    return False

# @KiraDevX | @zox_z7 | @YO4RU
