# @KiraDevX
# @zox_z7
# @YO4RU

from packets.aes_packets import EnC_PacKeT
from packets.packet_decode import DecodE_HeX

# @KiraDevX | @zox_z7 | @YO4RU
async def GeneRaTePk(Pk , N , K , V):
    # @KiraDevX | @zox_z7 | @YO4RU
    PkEnc = await EnC_PacKeT(Pk , K , V)
    _ = await DecodE_HeX(int(len(PkEnc) // 2))
    if len(_) == 2: HeadEr = N + "000000"
    elif len(_) == 3: HeadEr = N + "00000"
    elif len(_) == 4: HeadEr = N + "0000"
    elif len(_) == 5: HeadEr = N + "000"
    else: print('ErroR => GeneRatinG ThE PacKeT !! ')
    return bytes.fromhex(HeadEr + _ + PkEnc)

# @KiraDevX | @zox_z7 | @YO4RU
