# @KiraDevX
# @zox_z7
# @YO4RU

import asyncio
from design import get_random_color
from messaging import SEndMsG, SEndPacKeT, safe_send_message
from packets import ExiT
from squad_actions import GenJoinSquadsPacket
from state import state

# @KiraDevX | @zox_z7 | @YO4RU
async def handle_msg(response, uid, chat_id, XX, inPuTMsG, inPuTMsGRaw, key, iv, region):
    # @KiraDevX | @zox_z7 | @YO4RU
    if (inPuTMsG.strip() == '/msg' or inPuTMsG.startswith('/msg ')):
        try:
            parts = inPuTMsG.strip().split(None, 2)
            if len(parts) >= 3:
                t_code = parts[1]
                t_msg = parts[2]
                await safe_send_message(XX, f"[B][C][00B8A9]>> Sending squad messages <<", uid, chat_id, key, iv)
                # @KiraDevX | @zox_z7 | @YO4RU
                async def run_msg_attack():
                    # @KiraDevX | @zox_z7 | @YO4RU
                    try:
                        join_p = await GenJoinSquadsPacket(t_code, key, iv)
                        await SEndPacKeT(state.whisper_writer, state.online_writer, 'OnLine', join_p)
                        await asyncio.sleep(1.5)
                        for _ in range(30):
                            t_msg_colored = f"[b][c]{get_random_color()}{t_msg}"
                            msg_p = await SEndMsG(XX, t_msg_colored, uid, chat_id, key, iv)
                            await SEndPacKeT(state.whisper_writer, state.online_writer, 'ChaT', msg_p)
                            await asyncio.sleep(0.3)
                        exit_p = await ExiT(None, key, iv)
                        await SEndPacKeT(state.whisper_writer, state.online_writer, 'OnLine', exit_p)
                    except Exception as e:
                        print(f"MsG aTTaCk ERRoR: {e}")
                        await safe_send_message(XX, f"[B][C][FF2E63]>> Failed: {str(e)} <<", uid, chat_id, key, iv)
                asyncio.create_task(run_msg_attack())
            else:
                await safe_send_message(XX, "[B][C][F6416C]Use: /msg <code> <text>", uid, chat_id, key, iv)
        except Exception as e:
            print(f"MSG Command Error: {e}")
        return True
    return False

# @KiraDevX | @zox_z7 | @YO4RU
