# @KiraDevX
# @zox_z7
# @YO4RU

import asyncio
import json
from commands.dispatch import dispatch_command
from connections.keepalive import _keep_alive
from messaging import DecodeWhisperMessage, SEndPacKeT
from packets import AuthClan, DeCode_PackEt
from spam_loops import spm_loop
from state import state

# @KiraDevX | @zox_z7 | @YO4RU
async def TcPChaT(ip, port, AutHToKen, key, iv, LoGinDaTaUncRypTinG, ready_event, region, reconnect_delay=0.5):
    # @KiraDevX | @zox_z7 | @YO4RU
    print(region, 'TCP CHAT')
    while True:
        try:
            reader, writer = await asyncio.open_connection(ip, int(port))
            state.whisper_writer = writer
            bytes_payload = bytes.fromhex(AutHToKen)
            state.whisper_writer.write(bytes_payload)
            await state.whisper_writer.drain()
            asyncio.create_task(_keep_alive(writer))
            ready_event.set()
            if LoGinDaTaUncRypTinG.Clan_ID:
                clan_id = LoGinDaTaUncRypTinG.Clan_ID
                clan_compiled_data = LoGinDaTaUncRypTinG.Clan_Compiled_Data
                print('\n - TarGeT BoT in CLan ! ')
                print(f' - Clan Uid > {clan_id}')
                print(f' - BoT ConnEcTed WiTh CLan ChaT SuccEssFuLy ! ')
                pK = await AuthClan(clan_id, clan_compiled_data, key, iv)
                if state.whisper_writer: state.whisper_writer.write(pK); await state.whisper_writer.drain()

            for uid in state.spam_targets:
                if uid not in state.spm_tasks or state.spm_tasks[uid].done():
                    task = asyncio.create_task(spm_loop(uid, key, iv))
                    state.spm_tasks[uid] = task
                    print(f"Resumed spam for {uid}")

            while True:
                data = await reader.read(9999)
                if not data: break
                if data.hex().startswith("120000"):
                    msg = await DeCode_PackEt(data.hex()[10:])
                    chatdata = json.loads(msg)
                    try:
                        response = await DecodeWhisperMessage(data.hex()[10:])
                        uid = response.Data.uid
                        chat_id = response.Data.Chat_ID
                        XX = response.Data.chat_type
                        inPuTMsGRaw = response.Data.msg
                        inPuTMsG = inPuTMsGRaw.lower()
                    except:
                        response = None
                    if response:
                        if await dispatch_command(response, uid, chat_id, XX, inPuTMsG, inPuTMsGRaw, key, iv, region):
                            continue
                        response = None
            if state.whisper_writer:
                state.whisper_writer.close(); await state.whisper_writer.wait_closed(); state.whisper_writer = None
        except Exception as e: print(f"Error - {ip}:{port} - {e}"); state.whisper_writer = None
        await asyncio.sleep(reconnect_delay)

# @KiraDevX | @zox_z7 | @YO4RU
