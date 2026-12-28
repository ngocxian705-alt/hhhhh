# @KiraDevX
# @zox_z7
# @YO4RU

from codec.colors import Kira_CoLor
from codec.packet_framing import GeneRaTePk
from codec.proto_builder import CrEaTe_ProTo

# @KiraDevX | @zox_z7 | @YO4RU
def OpenSq(K , V):
    # @KiraDevX | @zox_z7 | @YO4RU
    fields = {1: 1, 2: {2: "\u0001", 3: 1, 4: 1, 5: "en", 9: 1, 11: 1, 13: 1, 14: {2: 5756, 6: 11, 8: "1.135.3", 9: 2, 10: 4}}}
    return GeneRaTePk(str(CrEaTe_ProTo(fields).hex()) , '0515' , K , V)

# @KiraDevX | @zox_z7 | @YO4RU
def ChSq(Nu , Uid , K , V):
    # @KiraDevX | @zox_z7 | @YO4RU
    fields = {1: 17, 2: {1: int(Uid), 2: 1, 3: int(Nu - 1), 4: 62, 5: "\u001a", 8: 5, 13: 329}}
    return GeneRaTePk(str(CrEaTe_ProTo(fields).hex()) , '0515' , K , V)

# @KiraDevX | @zox_z7 | @YO4RU
def ExitSq(id , K , V):
    # @KiraDevX | @zox_z7 | @YO4RU
    fields = {
        1: 7,
        2: {
            1: int(11037044965)
        }
        }
    return GeneRaTePk(str(CrEaTe_ProTo(fields).hex()) , '0515' , K , V)

# @KiraDevX | @zox_z7 | @YO4RU
def SendSq(Nu , Uid , K , V):
    # @KiraDevX | @zox_z7 | @YO4RU
    fields = {1: 2 , 2: {1: int(Uid) , 2: "ME" , 4: int(Nu)}}
    return GeneRaTePk(str(CrEaTe_ProTo(fields).hex()) , '0515' , K , V)

# @KiraDevX | @zox_z7 | @YO4RU
def JoinSq(code, key, iv):
    # @KiraDevX | @zox_z7 | @YO4RU
    fields = {}
    fields[1] = 4
    fields[2] = {}
    fields[2][4] = bytes.fromhex("01090a0b121920")
    fields[2][5] = str(code)
    fields[2][6] = 6
    fields[2][8] = 1
    fields[2][9] = {}
    fields[2][9][2] = 800
    fields[2][9][6] = 11
    fields[2][9][8] = "1.135.3"
    fields[2][9][9] = 5
    fields[2][9][10] = 1
    return GeneRaTePk(str(CrEaTe_ProTo(fields).hex()), '0515', key, iv)

# @KiraDevX | @zox_z7 | @YO4RU
def GhostSq(player_id , nm , secret_code , key ,iv):
    # @KiraDevX | @zox_z7 | @YO4RU
    fields = {
        1: 61,
        2: {
            1: int(player_id),  
            2: {
                1: int(player_id),  
                2: 1159,  
                3: f"[b][c][{Kira_CoLor()}]{nm}",  
                5: 12,  
                6:999,
                7: 1,
                8: {
                    2: 1,
                    3: 1,
                },
                9: 3,
            },
            3: secret_code,},}
    return GeneRaTePk(str(CrEaTe_ProTo(fields).hex()), '0515', key, iv)

# @KiraDevX | @zox_z7 | @YO4RU
