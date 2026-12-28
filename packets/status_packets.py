# @KiraDevX
# @zox_z7
# @YO4RU

from packets.packet_framing import GeneRaTePk
from packets.uid_codec import EnC_Uid

# @KiraDevX | @zox_z7 | @YO4RU
async def GeT_Status(PLayer_Uid , K , V):
    # @KiraDevX | @zox_z7 | @YO4RU
    PLayer_Uid = await EnC_Uid(PLayer_Uid , Tp = 'Uid')
    if len(PLayer_Uid) == 8: Pk = f'080112080a04{PLayer_Uid}1005'
    elif len(PLayer_Uid) == 10: Pk = f"080112090a05{PLayer_Uid}1005"
    return await GeneRaTePk(Pk , '0f15' , K , V)

# @KiraDevX | @zox_z7 | @YO4RU
