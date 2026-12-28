# @KiraDevX
# @zox_z7
# @YO4RU

from packets.banner import xBunnEr
from packets.colors import Kira_CoLor
from packets.packet_framing import GeneRaTePk
from packets.proto_builder import CrEaTe_ProTo

# @KiraDevX | @zox_z7 | @YO4RU
async def SPam_Room(Uid , Rm , Nm , K , V):
    # @KiraDevX | @zox_z7 | @YO4RU
    fields = {1: 78, 2: {1: int(Rm), 2: f"[{Kira_CoLor()}]{Nm}", 3: {2: 1, 3: 1}, 4: 330, 5: 1, 6: 201, 10: xBunnEr(), 11: int(Uid), 12: 1}}
    return await GeneRaTePk((await CrEaTe_ProTo(fields)).hex() , '0e15' , K , V)

# @KiraDevX | @zox_z7 | @YO4RU
