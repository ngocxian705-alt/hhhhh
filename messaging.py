# @KiraDevX
# @zox_z7
# @YO4RU

import asyncio
from Pb2 import DEcwHisPErMsG_pb2, sQ_pb2
from packets import xSEndMsg, xSEndMsgsQ
from state import state

# @KiraDevX | @zox_z7 | @YO4RU
async def DecodeWhisperMessage(hex_packet):
    # @KiraDevX | @zox_z7 | @YO4RU
    packet = bytes.fromhex(hex_packet)
    proto = DEcwHisPErMsG_pb2.DecodeWhisper()
    proto.ParseFromString(packet)
    return proto

# @KiraDevX | @zox_z7 | @YO4RU
async def decode_team_packet(hex_packet):
    # @KiraDevX | @zox_z7 | @YO4RU
    packet = bytes.fromhex(hex_packet)
    proto = sQ_pb2.recieved_chat()
    proto.ParseFromString(packet)
    return proto

# @KiraDevX | @zox_z7 | @YO4RU
async def cHTypE(H):
    # @KiraDevX | @zox_z7 | @YO4RU
    if not H: return 'Squid'
    elif H == 1: return 'CLan'
    elif H == 2: return 'PrivaTe'

# @KiraDevX | @zox_z7 | @YO4RU
# @KiraDevX | @zox_z7 | @YO4RU
def _strip_emoji(text):
    # @KiraDevX | @zox_z7 | @YO4RU
    import unicodedata
    out = []
    for ch in str(text):
        o = ord(ch)
        if o in (0xFE0F, 0x200D) or 0x1F000 <= o <= 0x1FAFF or 0x2600 <= o <= 0x27BF or 0x2B00 <= o <= 0x2BFF:
            continue
        if unicodedata.category(ch) in ('So', 'Sk'):
            continue
        out.append(ch)
    return ''.join(out)

async def SEndMsG(H, message, Uid, chat_id, key, iv):
    # @KiraDevX | @zox_z7 | @YO4RU
    TypE = await cHTypE(H)
    message = _strip_emoji(message)
    try:
        state.push_log("out", message)
    except Exception:
        pass
    if TypE == 'Squid': msg_packet = await xSEndMsgsQ(message, chat_id, key, iv)
    elif TypE == 'CLan': msg_packet = await xSEndMsg(message, 1, Uid, chat_id, key, iv)
    elif TypE == 'PrivaTe': msg_packet = await xSEndMsg(message, 2, Uid, Uid, key, iv)
    else: return None
    return msg_packet

# @KiraDevX | @zox_z7 | @YO4RU
async def SEndPacKeT(OnLinE, ChaT, TypE, PacKeT):
    # @KiraDevX | @zox_z7 | @YO4RU
    if TypE == 'ChaT' and ChaT: state.whisper_writer.write(PacKeT); await state.whisper_writer.drain()
    elif TypE == 'OnLine': state.online_writer.write(PacKeT); await state.online_writer.drain()
    else: return 'UnsoPorTed TypE ! >> ErrrroR (:():)'

# @KiraDevX | @zox_z7 | @YO4RU
async def safe_send_message(chat_type, message, uid, chat_id, key, iv):
    # @KiraDevX | @zox_z7 | @YO4RU
    try:
        packet = await SEndMsG(chat_type, message, uid, chat_id, key, iv)
        if packet:
            await SEndPacKeT(state.whisper_writer, state.online_writer, 'ChaT', packet)
    except Exception as e:
        print(f"safe_send_message error: {e}")

# @KiraDevX | @zox_z7 | @YO4RU

# @KiraDevX | @zox_z7 | @YO4RU
async def _run_api(func, *args):
    # @KiraDevX | @zox_z7 | @YO4RU
    try:
        return await asyncio.to_thread(func, *args)
    except AttributeError:
        loop = asyncio.get_event_loop()
        return await loop.run_in_executor(None, func, *args)
