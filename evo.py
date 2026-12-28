# @KiraDevX
# @zox_z7
# @YO4RU

import asyncio
from messaging import SEndPacKeT
from packets import Emote_k
from state import state

# @KiraDevX | @zox_z7 | @YO4RU
EVO_IDS = [
    909000063, 909000075, 909040010, 909000081, 909039011,
    909045001, 909038012, 909042008, 909051003, 909035012,
    909000098, 909033002, 909037011, 909049010, 909041005,
    909038010, 909033001, 909035007, 909000090, 909000085,
    909000068
]

# @KiraDevX | @zox_z7 | @YO4RU
async def evo_gun_cycle(uids, evo_ids_list, key, iv, region):
    # @KiraDevX | @zox_z7 | @YO4RU
    cycle_count = 0
    while state.evo_cycle_running:
        cycle_count += 1
        print(f"Starting Evo Gun cycle # #{cycle_count}")
        for emote_id in evo_ids_list:
            if not state.evo_cycle_running:
                break
            print(f"Sending Evo Emote ID: {emote_id}")
            for uid_str in uids:
                try:
                    uid_int = int(uid_str)
                    H = await Emote_k(uid_int, int(emote_id), key, iv, region)
                    await SEndPacKeT(state.whisper_writer, state.online_writer, 'OnLine', H)
                except Exception as e:
                    print(f"Error sending emote {emote_id} to {uid_str}: {e}")
            if state.evo_cycle_running:
                for i in range(5):
                    if not state.evo_cycle_running:
                        break
                    await asyncio.sleep(1)
        if state.evo_cycle_running:
            print("Finished 1 cycle of 21 guns. Waiting 2 seconds then repeating...")
            await asyncio.sleep(2)
    print("Stopped Evo cycle.")

# @KiraDevX | @zox_z7 | @YO4RU
