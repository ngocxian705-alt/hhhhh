# @KiraDevX
# @zox_z7
# @YO4RU

import asyncio
from messaging import SEndPacKeT
from squad_actions import SPamSq, SPamSqForSpm
from state import SPAM_INTERVAL, state

# @KiraDevX | @zox_z7 | @YO4RU
async def spm_loop(uid, key, iv, interval=0.5):
    # @KiraDevX | @zox_z7 | @YO4RU
    while True:
        try:
            if state.online_writer is not None:
                packet = await SPamSqForSpm(uid, key, iv)
                await SEndPacKeT(state.whisper_writer, state.online_writer, 'OnLine', packet)
            else:
                await asyncio.sleep(1)
        except asyncio.CancelledError:
            print(f"spm_loop for {uid} cancelled")
            break
        except Exception as e:
            print(f"spm_loop error for {uid}: {e}")
        await asyncio.sleep(interval)

# @KiraDevX | @zox_z7 | @YO4RU
async def spam_loop(key, iv):
    # @KiraDevX | @zox_z7 | @YO4RU
    state.spam_running = True
    while state.spam_running:
        if state.online_writer is not None and state.spam_targets:
            for uid in list(state.spam_targets):
                try:
                    packet = await SPamSq(uid, key, iv)
                    await SEndPacKeT(state.whisper_writer, state.online_writer, 'OnLine', packet)
                except Exception as e:
                    print(f"Spam error for {uid}: {e}")
        await asyncio.sleep(SPAM_INTERVAL)
    print("Spam loop stopped")

# @KiraDevX | @zox_z7 | @YO4RU
async def start_spam_if_needed(key, iv):
    # @KiraDevX | @zox_z7 | @YO4RU
    if state.spam_task is None or state.spam_task.done():
        if state.spam_running:
            state.spam_running = False
        state.spam_task = asyncio.create_task(spam_loop(key, iv))

# @KiraDevX | @zox_z7 | @YO4RU
