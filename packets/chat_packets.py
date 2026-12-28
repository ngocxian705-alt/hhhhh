# @KiraDevX
# @zox_z7
# @YO4RU

from packets.banner import xBunnEr
from packets.packet_framing import GeneRaTePk
from packets.proto_builder import CrEaTe_ProTo
from packets.uid_codec import EnC_Uid

# @KiraDevX | @zox_z7 | @YO4RU
async def xSEndMsg(Msg , Tp , Tp2 , id , K , V):
    # @KiraDevX | @zox_z7 | @YO4RU
    feilds = {1: id , 2: Tp2 , 3: Tp, 4: Msg, 5: 1735129800, 7: 2, 9: {1: "Kira", 2: int(await xBunnEr()), 3: 901048018, 4: 330, 5: 909034009, 8: "Kira", 10: 1, 11: 1, 13: {1: 2}, 14: {1: 12484827014, 2: 8, 3: "\u0010\u0015\b\n\u000b\u0013\f\u000f\u0011\u0004\u0007\u0002\u0003\r\u000e\u0012\u0001\u0005\u0006"}, 12: 0}, 10: "en", 13: {3: 1}}
    Pk = (await CrEaTe_ProTo(feilds)).hex()
    Pk = "080112" + await EnC_Uid(len(Pk) // 2, Tp='Uid') + Pk
    return await GeneRaTePk(Pk, '1201', K, V)

# @KiraDevX | @zox_z7 | @YO4RU
async def xSEndMsgsQ(Msg , id , K , V):
    # @KiraDevX | @zox_z7 | @YO4RU
    fields = {1: id , 2: id , 4: Msg , 5: 1756580149, 7: 2, 8: 904990072, 9: {1: "Kira", 2: await xBunnEr(), 4: 330, 5: 827001005, 8: "Kira", 10: 1, 11: 1, 13: {1: 2}, 14: {1: 1158053040, 2: 8, 3: "\u0010\u0015\b\n\u000b\u0015\f\u000f\u0011\u0004\u0007\u0002\u0003\r\u000e\u0012\u0001\u0005\u0006"}}, 10: "en", 13: {2: 2, 3: 1}}
    Pk = (await CrEaTe_ProTo(fields)).hex()
    Pk = "080112" + await EnC_Uid(len(Pk) // 2, Tp='Uid') + Pk
    return await GeneRaTePk(Pk, '1201', K, V)

# @KiraDevX | @zox_z7 | @YO4RU
async def AutH_Chat(T , uid, code , K, V):
    # @KiraDevX | @zox_z7 | @YO4RU
    fields = {
  1: T,
  2: {
    1: uid,
    3: "en",
    4: str(code)
  }
}
    return await GeneRaTePk((await CrEaTe_ProTo(fields)).hex() , '1215' , K , V)

# @KiraDevX | @zox_z7 | @YO4RU
async def Msg_Sq(msg, owner, bot, K, V):
    # @KiraDevX | @zox_z7 | @YO4RU
    fields = {
    1: 1,
    2: 2,
    2: {
        1: bot,
        2: owner,
        4: msg,
        5: 1757799182,
        7: 2,
        9: {
            1: "KiraDev",
            2: await xBunnEr(),
            3: 909000024,
            4: 330,
            5: 909000024,
            7: 2,
            10: 1,
            11: 1,
            12: 0,
            13: {1: 2},
            14: {
                1: bot,
                2: 8,
                3: "\u0010\u0015\b\n\u000b\u0013\f\u000f\u0011\u0004\u0007\u0002\u0003\r\u000e\u0012\u0001\u0005\u0006"
            }
        },
        10: "ar",
        13: {3: 1},
        14: ""
    }
}
    proto_bytes = await CrEaTe_ProTo(fields)
    return await GeneRaTePk(proto_bytes.hex(), '1215', K, V)

# @KiraDevX | @zox_z7 | @YO4RU
