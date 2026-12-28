# @KiraDevX
# @zox_z7
# @YO4RU

import asyncio
from design import admin_message, help_messages, welcome_message
from messaging import SEndMsG, SEndPacKeT
from state import state

# @KiraDevX | @zox_z7 | @YO4RU
async def handle_welcome(response, uid, chat_id, XX, inPuTMsG, inPuTMsGRaw, key, iv, region):
    # @KiraDevX | @zox_z7 | @YO4RU
    if inPuTMsG in (""):
        uid = response.Data.uid
        chat_id = response.Data.Chat_ID
        msg1 = welcome_message()
        P = await SEndMsG(response.Data.chat_type, msg1, uid, chat_id, key, iv)
        await SEndPacKeT(state.whisper_writer, state.online_writer, 'ChaT', P)
    return False

# @KiraDevX | @zox_z7 | @YO4RU
async def handle_admin(response, uid, chat_id, XX, inPuTMsG, inPuTMsGRaw, key, iv, region):
    # @KiraDevX | @zox_z7 | @YO4RU
    if inPuTMsG.strip() == "/admin":
        uid = response.Data.uid
        chat_id = response.Data.Chat_ID
        msg = admin_message()
        P = await SEndMsG(response.Data.chat_type, msg, uid, chat_id, key, iv)
        await SEndPacKeT(state.whisper_writer, state.online_writer, 'ChaT', P)
    return False

# @KiraDevX | @zox_z7 | @YO4RU
async def handle_help(response, uid, chat_id, XX, inPuTMsG, inPuTMsGRaw, key, iv, region):
    # @KiraDevX | @zox_z7 | @YO4RU
    if inPuTMsG.strip() == "/help":
        uid = response.Data.uid
        chat_id = response.Data.Chat_ID
        for _m in help_messages():
            P = await SEndMsG(response.Data.chat_type, _m, uid, chat_id, key, iv)
            await SEndPacKeT(state.whisper_writer, state.online_writer, 'ChaT', P)
            await asyncio.sleep(0.3)
    return False

# @KiraDevX | @zox_z7 | @YO4RU
