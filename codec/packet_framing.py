# @KiraDevX
# @zox_z7
# @YO4RU

from codec.aes_packets import EnC_PacKeT

# @KiraDevX | @zox_z7 | @YO4RU
def DecodE_HeX(H):
    # @KiraDevX | @zox_z7 | @YO4RU
    R = hex(H) 
    F = str(R)[2:]
    if len(F) == 1: F = "0" + F ; return F
    else: return F

# @KiraDevX | @zox_z7 | @YO4RU
def GeneRaTePk(Pk , N , K , V):
    # @KiraDevX | @zox_z7 | @YO4RU
    PkEnc = EnC_PacKeT(Pk , K , V)
    _ = DecodE_HeX(int(len(PkEnc) // 2))
    if len(_) == 2: HeadEr = N + "000000"
    elif len(_) == 3: HeadEr = N + "00000"
    elif len(_) == 4: HeadEr = N + "0000"
    elif len(_) == 5: HeadEr = N + "000"
    return bytes.fromhex(HeadEr + _ + PkEnc)

# @KiraDevX | @zox_z7 | @YO4RU
