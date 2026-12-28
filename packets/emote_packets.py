# @KiraDevX
# @zox_z7
# @YO4RU

from packets.packet_framing import GeneRaTePk
from packets.proto_builder import CrEaTe_ProTo

# @KiraDevX | @zox_z7 | @YO4RU
async def Emote_k(TarGeT , idT, K, V,region):
    # @KiraDevX | @zox_z7 | @YO4RU
    fields = {
        1: 21,
        2: {
            1: 804266360,
            2: 909000001,
            5: {
                1: TarGeT,
                3: idT,
            }
        }
    }
    if region.lower() == "ind":
        packet = '0514'
    elif region.lower() == "bd":
        packet = "0519"
    else:
        packet = "0515"
    return await GeneRaTePk((await CrEaTe_ProTo(fields)).hex() , packet , K , V)

# @KiraDevX | @zox_z7 | @YO4RU
