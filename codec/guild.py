# @KiraDevX
# @zox_z7
# @YO4RU

# @KiraDevX | @zox_z7 | @YO4RU
def GuiLd_AccEss(Tg , Nm , Uid , BLk , OwN , AprV):
    # @KiraDevX | @zox_z7 | @YO4RU
    return Tg in Nm and Uid not in BLk and Uid in (OwN | AprV)

# @KiraDevX | @zox_z7 | @YO4RU
def ChEck_Commande(id):
    # @KiraDevX | @zox_z7 | @YO4RU
    return "<" not in id and ">" not in id and "[" not in id and "]" not in id

# @KiraDevX | @zox_z7 | @YO4RU
