# @KiraDevX
# @zox_z7
# @YO4RU

import asyncio
from messaging import SEndMsG, SEndPacKeT
from state import state
from packets import ExiT
from squad_actions import GhostPakcet, JoinSq_original

# @KiraDevX | @zox_z7 | @YO4RU
async def handle_ghost(response, uid, chat_id, XX, inPuTMsG, inPuTMsGRaw, key, iv, region):
    # @KiraDevX | @zox_z7 | @YO4RU
    if (inPuTMsG.strip() == '/ghost' or inPuTMsG.startswith('/ghost ')):
        parts = inPuTMsG.split(' ', 2)
        if len(parts) >= 3:
            teamcode = parts[1].strip()
            name = parts[2].strip()
            if state.bot_uid is not None:
                try:
                    state.pending_ghost_future = asyncio.Future()
                    join_pkt = await JoinSq_original(teamcode, key, iv)
                    await SEndPacKeT(state.whisper_writer, state.online_writer, 'OnLine', join_pkt)
                    try:
                        await asyncio.wait_for(state.pending_ghost_future, timeout=8.0)
                    except asyncio.TimeoutError:
                        reply = f"[B][C][F9ED69]>> No squad reply <<"
                        P = await SEndMsG(response.Data.chat_type, reply, uid, chat_id, key, iv)
                        await SEndPacKeT(state.whisper_writer, state.online_writer, 'ChaT', P)
                        state.pending_ghost_future = None
                        return True
                    leave_pkt = await ExiT(None, key, iv)
                    await SEndPacKeT(state.whisper_writer, state.online_writer, 'OnLine', leave_pkt)
                    await asyncio.sleep(0.2)
                    for _ in range(4):
                        ghost_pkt = await GhostPakcet(state.ghost_team_id, name, state.ghost_squad_code, key, iv)
                        await SEndPacKeT(state.whisper_writer, state.online_writer, 'OnLine', ghost_pkt)
                        await asyncio.sleep(0.1)
                    reply = f"[B][C][3EC1D3]>> In {teamcode} as {name} <<"
                    P = await SEndMsG(response.Data.chat_type, reply, uid, chat_id, key, iv)
                    await SEndPacKeT(state.whisper_writer, state.online_writer, 'ChaT', P)
                    state.pending_ghost_future = None
                except Exception as e:
                    reply = f"[B][C][FF4081]>> Error: {str(e)} <<"
                    P = await SEndMsG(response.Data.chat_type, reply, uid, chat_id, key, iv)
                    await SEndPacKeT(state.whisper_writer, state.online_writer, 'ChaT', P)
                    state.pending_ghost_future = None
            else:
                reply = f"[B][C][FF9A00]>> Bot UID missing <<"
                P = await SEndMsG(response.Data.chat_type, reply, uid, chat_id, key, iv)
                await SEndPacKeT(state.whisper_writer, state.online_writer, 'ChaT', P)
        else:
            reply = f"[B][C][B388FF]Use: /ghost <code> <name>"
            P = await SEndMsG(response.Data.chat_type, reply, uid, chat_id, key, iv)
            await SEndPacKeT(state.whisper_writer, state.online_writer, 'ChaT', P)
    return False

# @KiraDevX | @zox_z7 | @YO4RU
