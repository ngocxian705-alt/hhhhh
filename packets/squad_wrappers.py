# @KiraDevX
# @zox_z7
# @YO4RU

from packets.invite_packets import SendInvite
from packets.squad_create import ChangeSquadTo5, CreateNewSquad

# @KiraDevX | @zox_z7 | @YO4RU
async def OpEnSq(K, V, region):
    # @KiraDevX | @zox_z7 | @YO4RU
    return await CreateNewSquad(K, V, region)

# @KiraDevX | @zox_z7 | @YO4RU
async def cHSq(Nu, Uid, K, V, region):
    # @KiraDevX | @zox_z7 | @YO4RU
    return await ChangeSquadTo5(Uid, K, V, region)

# @KiraDevX | @zox_z7 | @YO4RU
async def SEnd_InV(Nu, Uid, K, V, region):
    # @KiraDevX | @zox_z7 | @YO4RU
    return await SendInvite(Uid, K, V, region)

# @KiraDevX | @zox_z7 | @YO4RU
