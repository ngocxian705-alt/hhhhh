# @KiraDevX
# @zox_z7
# @YO4RU

from packets.packet_framing import GeneRaTePk
from packets.proto_builder import CrEaTe_ProTo

# @KiraDevX | @zox_z7 | @YO4RU
async def AuthClan(CLan_Uid, AuTh, K, V):
    # @KiraDevX | @zox_z7 | @YO4RU
    fields = {1: 3, 2: {1: int(CLan_Uid), 2: 1, 4: str(AuTh)}}
    return await GeneRaTePk((await CrEaTe_ProTo(fields)).hex() , '1201' , K , V)

# @KiraDevX | @zox_z7 | @YO4RU
async def AutH_GlobAl(K, V):
    # @KiraDevX | @zox_z7 | @YO4RU
    fields = {
    1: 3,
    2: {
        2: 5,
        3: "en"
    }
    }
    return await GeneRaTePk((await CrEaTe_ProTo(fields)).hex() , '1215' , K , V)

# @KiraDevX | @zox_z7 | @YO4RU
