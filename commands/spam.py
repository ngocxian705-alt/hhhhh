# @KiraDevX
# @zox_z7
# @YO4RU

import asyncio
from messaging import SEndMsG, SEndPacKeT
from state import state
from spam_loops import spm_loop
from spam_storage import save_spam_targets

# @KiraDevX | @zox_z7 | @YO4RU
async def handle_spm(response, uid, chat_id, XX, inPuTMsG, inPuTMsGRaw, key, iv, region):
    # @KiraDevX | @zox_z7 | @YO4RU
    if (inPuTMsG.strip() == '/spm' or inPuTMsG.startswith('/spm ')):
        parts = inPuTMsG.strip().split()
        if len(parts) >= 2:
            target_uid = parts[1].strip()
            if target_uid.isdigit():
                if target_uid in state.spm_tasks:
                    state.spm_tasks[target_uid].cancel()
                    del state.spm_tasks[target_uid]
                state.spam_targets.add(target_uid)
                save_spam_targets()
                task = asyncio.create_task(spm_loop(target_uid, key, iv))
                state.spm_tasks[target_uid] = task
                reply = f"[B][C][7C4DFF]>> Spam started <<"
            else:
                reply = f"[B][C][FFDE7D]>> Enter a UID <<"
        else:
            reply = f"[B][C][08D9D6]Use: /spm <uid>"
        P = await SEndMsG(response.Data.chat_type, reply, uid, chat_id, key, iv)
        await SEndPacKeT(state.whisper_writer, state.online_writer, 'ChaT', P)
        return True
    return False

# @KiraDevX | @zox_z7 | @YO4RU
async def handle_stp(response, uid, chat_id, XX, inPuTMsG, inPuTMsGRaw, key, iv, region):
    # @KiraDevX | @zox_z7 | @YO4RU
    if (inPuTMsG.strip() == '/stp' or inPuTMsG.startswith('/stp ')):
        parts = inPuTMsG.strip().split()
        if len(parts) >= 2:
            target_uid = parts[1].strip()
            if target_uid in state.spm_tasks:
                state.spm_tasks[target_uid].cancel()
                del state.spm_tasks[target_uid]
                if target_uid in state.spam_targets:
                    state.spam_targets.remove(target_uid)
                    save_spam_targets()
                reply = f"[B][C][00E5A0]>> Spam stopped <<"
            else:
                reply = f"[B][C][F9ED69]>> No active spam <<"
        else:
            reply = f"[B][C][FF9A00]Use: /stp <uid>"
        P = await SEndMsG(response.Data.chat_type, reply, uid, chat_id, key, iv)
        await SEndPacKeT(state.whisper_writer, state.online_writer, 'ChaT', P)
        return True
    return False

# @KiraDevX | @zox_z7 | @YO4RU
