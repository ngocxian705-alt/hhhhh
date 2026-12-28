# @KiraDevX
# @zox_z7
# @YO4RU

import asyncio
from messaging import SEndMsG, SEndPacKeT
from state import state
from packets import ExiT, OpEnSq, SEnd_InV, cHSq
from squad_actions import JoinSq_original

# @KiraDevX | @zox_z7 | @YO4RU
async def handle_squad_6(response, uid, chat_id, XX, inPuTMsG, inPuTMsGRaw, key, iv, region):
    # @KiraDevX | @zox_z7 | @YO4RU
    if inPuTMsG.startswith("/6"):
        try:
            uid = response.Data.uid
            chat_id = response.Data.Chat_ID
            chat_type = response.Data.chat_type
            message = f"[B][C][08D9D6]>> Accept my invite in 3s <<"
            P = await SEndMsG(chat_type, message, uid, chat_id, key, iv)
            await SEndPacKeT(state.whisper_writer, state.online_writer, 'ChaT', P)
            leave_pkt = await ExiT(uid, key, iv)
            await SEndPacKeT(state.whisper_writer, state.online_writer, 'OnLine', leave_pkt)
            await asyncio.sleep(0.5)
            PAc = await OpEnSq(key, iv, region)
            await SEndPacKeT(state.whisper_writer, state.online_writer, 'OnLine', PAc)
            C = await cHSq(6, uid, key, iv, region)
            await asyncio.sleep(0.5)
            await SEndPacKeT(state.whisper_writer, state.online_writer, 'OnLine', C)
            V = await SEnd_InV(6, uid, key, iv, region)
            await asyncio.sleep(0.5)
            await SEndPacKeT(state.whisper_writer, state.online_writer, 'OnLine', V)
            await asyncio.sleep(3.5)
            E = await ExiT(None, key, iv)
            await SEndPacKeT(state.whisper_writer, state.online_writer, 'OnLine', E)
        except Exception as e:
            print(f"Creating team 6: {e}")
    return False

# @KiraDevX | @zox_z7 | @YO4RU
async def handle_squad_5(response, uid, chat_id, XX, inPuTMsG, inPuTMsGRaw, key, iv, region):
    # @KiraDevX | @zox_z7 | @YO4RU
    if inPuTMsG.startswith("/5"):
        try:
            uid = response.Data.uid
            chat_id = response.Data.Chat_ID
            chat_type = response.Data.chat_type
            message = f"[B][C][08D9D6]>> Accept my invite in 3s <<"
            P = await SEndMsG(chat_type, message, uid, chat_id, key, iv)
            await SEndPacKeT(state.whisper_writer, state.online_writer, 'ChaT', P)
            leave_pkt = await ExiT(uid, key, iv)
            await SEndPacKeT(state.whisper_writer, state.online_writer, 'OnLine', leave_pkt)
            await asyncio.sleep(0.5)
            PAc = await OpEnSq(key, iv, region)
            await SEndPacKeT(state.whisper_writer, state.online_writer, 'OnLine', PAc)
            C = await cHSq(5, uid, key, iv, region)
            await asyncio.sleep(0.5)
            await SEndPacKeT(state.whisper_writer, state.online_writer, 'OnLine', C)
            V = await SEnd_InV(5, uid, key, iv, region)
            await asyncio.sleep(0.5)
            await SEndPacKeT(state.whisper_writer, state.online_writer, 'OnLine', V)
            await asyncio.sleep(3.5)
            E = await ExiT(None, key, iv)
            await SEndPacKeT(state.whisper_writer, state.online_writer, 'OnLine', E)
        except Exception as e:
            print(f"Creating team 5: {e}")
    return False

# @KiraDevX | @zox_z7 | @YO4RU
async def handle_join(response, uid, chat_id, XX, inPuTMsG, inPuTMsGRaw, key, iv, region):
    # @KiraDevX | @zox_z7 | @YO4RU
    if (inPuTMsG.strip() == '/join' or inPuTMsG.startswith('/join ')):
        if inPuTMsG.strip() == '/join':
            P = await SEndMsG(response.Data.chat_type, "[B][C][F9ED69]Use: /join <code>", uid, chat_id, key, iv)
            await SEndPacKeT(state.whisper_writer, state.online_writer, 'ChaT', P)
            return True
        CodE = inPuTMsG.split('/join ')[1].strip()
        try:
            EM = await JoinSq_original(CodE, key, iv)
            await SEndPacKeT(state.whisper_writer, state.online_writer, 'OnLine', EM)
            success_msg = f"[B][C][00E676]>> Squad joined <<"
            P = await SEndMsG(response.Data.chat_type, success_msg, uid, chat_id, key, iv)
            await SEndPacKeT(state.whisper_writer, state.online_writer, 'ChaT', P)
        except Exception as e:
            print(f"Join error: {e}")
            error_msg = f"[B][C][FF2E63]>> Join failed <<"
            P = await SEndMsG(response.Data.chat_type, error_msg, uid, chat_id, key, iv)
            await SEndPacKeT(state.whisper_writer, state.online_writer, 'ChaT', P)
    return False

# @KiraDevX | @zox_z7 | @YO4RU
