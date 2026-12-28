# @KiraDevX
# @zox_z7
# @YO4RU

import asyncio
import json
from connections.keepalive import _keep_alive
from messaging import SEndMsG, SEndPacKeT
from packets import AutH_Chat, DeCode_PackEt, GeTSQDaTa
from state import state

# @KiraDevX | @zox_z7 | @YO4RU
async def TcPOnLine(ip, port, key, iv, AutHToKen, reconnect_delay=0.5):
    # @KiraDevX | @zox_z7 | @YO4RU
    while True:
        try:
            reader, writer = await asyncio.open_connection(ip, int(port))
            state.online_writer = writer
            bytes_payload = bytes.fromhex(AutHToKen)
            state.online_writer.write(bytes_payload)
            await state.online_writer.drain()
            asyncio.create_task(_keep_alive(writer))
            while True:
                data2 = await reader.read(9999)
                if not data2: break
                if data2.hex().startswith('0500') and len(data2.hex()) > 1000:
                    try:
                        print(data2.hex()[10:])
                        packet = await DeCode_PackEt(data2.hex()[10:])
                        print(packet)
                        packet = json.loads(packet)
                        OwNer_UiD, CHaT_CoDe, SQuAD_CoDe = await GeTSQDaTa(packet)
                        if state.pending_ghost_future is not None and not state.pending_ghost_future.done():
                            state.ghost_team_id = OwNer_UiD
                            state.ghost_squad_code = SQuAD_CoDe
                            state.pending_ghost_future.set_result(True)
                            continue
                        JoinCHaT = await AutH_Chat(3, OwNer_UiD, CHaT_CoDe, key, iv)
                        await SEndPacKeT(state.whisper_writer, state.online_writer, 'ChaT', JoinCHaT)
                        message = f'@a 13513476553 909047001'
                        P = await SEndMsG(0, message, OwNer_UiD, OwNer_UiD, key, iv)
                        await SEndPacKeT(state.whisper_writer, state.online_writer, 'ChaT', P)
                    except:
                        if data2.hex().startswith('0500') and len(data2.hex()) > 1000:
                            try:
                                print(data2.hex()[10:])
                                packet = await DeCode_PackEt(data2.hex()[10:])
                                print(packet)
                                packet = json.loads(packet)
                                OwNer_UiD, CHaT_CoDe, SQuAD_CoDe = await GeTSQDaTa(packet)
                                if state.pending_ghost_future is not None and not state.pending_ghost_future.done():
                                    state.ghost_team_id = OwNer_UiD
                                    state.ghost_squad_code = SQuAD_CoDe
                                    state.pending_ghost_future.set_result(True)
                                    continue
                                JoinCHaT = await AutH_Chat(3, OwNer_UiD, CHaT_CoDe, key, iv)
                                await SEndPacKeT(state.whisper_writer, state.online_writer, 'ChaT', JoinCHaT)
                                message = f'Cool outfit!'
                                P = await SEndMsG(0, message, OwNer_UiD, OwNer_UiD, key, iv)
                                await SEndPacKeT(state.whisper_writer, state.online_writer, 'ChaT', P)
                            except:
                                pass
            if state.online_writer:
                state.online_writer.close(); await state.online_writer.wait_closed(); state.online_writer = None
        except Exception as e: print(f"- ErroR With {ip}:{port} - {e}"); state.online_writer = None
        await asyncio.sleep(reconnect_delay)

# @KiraDevX | @zox_z7 | @YO4RU
