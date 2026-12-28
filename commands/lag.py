# @KiraDevX
# @zox_z7
# @YO4RU

import asyncio
from messaging import SEndMsG, SEndPacKeT
from state import state
from packets import ExiT
from squad_actions import JoinSq_original, KiraLag

# @KiraDevX | @zox_z7 | @YO4RU
async def handle_lag(response, uid, chat_id, XX, inPuTMsG, inPuTMsGRaw, key, iv, region):
    # @KiraDevX | @zox_z7 | @YO4RU
    if (inPuTMsG.strip() == '/lag' or inPuTMsG.startswith('/lag ')):
        parts = inPuTMsG.strip().split()
        if len(parts) >= 2:
            teamcode = parts[1].strip()
            if state.bot_uid is not None:
                try:
                    start_msg = f"[B][C][FF6D00]>> Lag x30 on {teamcode} <<"
                    P = await SEndMsG(response.Data.chat_type, start_msg, uid, chat_id, key, iv)
                    await SEndPacKeT(state.whisper_writer, state.online_writer, 'ChaT', P)
                
                    for i in range(30):
                        try:
                            join_pkt = await JoinSq_original(teamcode, key, iv)
                            await SEndPacKeT(state.whisper_writer, state.online_writer, 'OnLine', join_pkt)
                            await asyncio.sleep(0.3)
                        
                            lag_pkt = await KiraLag(key, iv)
                            await SEndPacKeT(state.whisper_writer, state.online_writer, 'OnLine', lag_pkt)
                            await asyncio.sleep(0.2)
                        
                            leave_pkt = await ExiT(None, key, iv)
                            await SEndPacKeT(state.whisper_writer, state.online_writer, 'OnLine', leave_pkt)
                        
                            if (i + 1) % 5 == 0 or i == 29:
                                progress_msg = f"[B][C][FFEA00]>> Lag {i+1}/30 <<"
                                P = await SEndMsG(response.Data.chat_type, progress_msg, uid, chat_id, key, iv)
                                await SEndPacKeT(state.whisper_writer, state.online_writer, 'ChaT', P)
                        
                            await asyncio.sleep(0.2)
                        
                        except Exception as e:
                            print(f"Lag loop error at {i}: {e}")
                            continue
                
                    done_msg = f"[B][C][69F0AE]>> Lag done {teamcode} <<"
                    P = await SEndMsG(response.Data.chat_type, done_msg, uid, chat_id, key, iv)
                    await SEndPacKeT(state.whisper_writer, state.online_writer, 'ChaT', P)
                
                except Exception as e:
                    reply = f"[B][C][FF4081]>> Error: {str(e)} <<"
                    P = await SEndMsG(response.Data.chat_type, reply, uid, chat_id, key, iv)
                    await SEndPacKeT(state.whisper_writer, state.online_writer, 'ChaT', P)
            else:
                reply = f"[B][C][FF9A00]>> Bot UID missing <<"
                P = await SEndMsG(response.Data.chat_type, reply, uid, chat_id, key, iv)
                await SEndPacKeT(state.whisper_writer, state.online_writer, 'ChaT', P)
        else:
            reply = f"[B][C][40C4FF]Use: /lag <code>"
            P = await SEndMsG(response.Data.chat_type, reply, uid, chat_id, key, iv)
            await SEndPacKeT(state.whisper_writer, state.online_writer, 'ChaT', P)
        return True
    return False

# @KiraDevX | @zox_z7 | @YO4RU
