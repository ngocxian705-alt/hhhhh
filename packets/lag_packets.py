# @KiraDevX
# @zox_z7
# @YO4RU

from packets.packet_framing import GeneRaTePk
from packets.proto_builder import CrEaTe_ProTo

# @KiraDevX | @zox_z7 | @YO4RU
async def LagSquad(K,V):
    # @KiraDevX | @zox_z7 | @YO4RU
    fields = {
    1: 15,
    2: {
        1: 1124759936,
        2: 1
    }
    }
    return await GeneRaTePk((await CrEaTe_ProTo(fields)).hex() , '0515' , K , V)

# @KiraDevX | @zox_z7 | @YO4RU
