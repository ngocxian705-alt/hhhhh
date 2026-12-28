# @KiraDevX
# @zox_z7
# @YO4RU

import random
from codec.banner import xBunnEr
from codec.packet_framing import GeneRaTePk
from codec.proto_builder import CrEaTe_ProTo
from codec.uid_codec import EnC_Uid

# @KiraDevX | @zox_z7 | @YO4RU
def xMsgPr(Msg, Tp, Tp2, id, K, V):
    # @KiraDevX | @zox_z7 | @YO4RU
    feilds = {
        1: id,
        2: Tp2,
        3: Tp,
        4: Msg,
        5: 1735129800,
        7: 2,
        9: {
            1: "Kira",
            2: xBunnEr(),
            3: 901048018,
            4: 330,
            5: 909000014,
            8: "Kira",
            10: 1,
            11: random.choice([1]),
            13: {
                        1: 2,
                        2: 1, 
                    },
                    14: {                                   
                1: 1158053040,
                2: 8,
                3: "\u0010\u0015\b\n\u000b\u0015\f\u000f\u0011\u0004\u0007\u0002\u0003\r\u000e\u0012\u0001\u0005\u0006"
            }
        },
        10: "en",
        13: {
            2: 1,
            3: 1
        },
        14: {}

    }

    Pk = str(CrEaTe_ProTo(feilds).hex())
    Pk = "080112" + EnC_Uid(len(Pk) // 2, Tp='Uid') + Pk
    return GeneRaTePk(str(Pk), '1215', K, V)

# @KiraDevX | @zox_z7 | @YO4RU
def OpenCh(idT, sq, K, V):
    # @KiraDevX | @zox_z7 | @YO4RU
    fields = {
        1: 3,
        2: {
            1: idT,
            3: "fr",
            4: sq
        }
    }
    return GeneRaTePk(str(CrEaTe_ProTo(fields).hex()) , '1215' , K , V)

# @KiraDevX | @zox_z7 | @YO4RU
def MsqSq(msg, idT,  K, V):
    # @KiraDevX | @zox_z7 | @YO4RU
    fields = {
    1: 1,
    2: {
        1: 12404281032,
        2: idT,
        4: msg,
        7: 2,
        10: "fr",
        9: {
            1: "Kira",
            2: xBunnEr(),
            4: 330,
            5: 909000014,
            8: "Kira",
            10: 1,
            11: 1,
            12: {
                1: 2
            },
            14: {
                1: 1158053040,
                2: 8,
                3: "\u0010\u0015\b\n\u000b\u0015\f\u000f\u0011\u0004\u0007\u0002\u0003\r\u000e\u0012\u0001\u0005\u0006"
            }
        },
        13: {
            1: 2,
            2: 1
        },
        14:{}
    }
}
    
    return GeneRaTePk(str(CrEaTe_ProTo(fields).hex()) , '1215' , K , V)

# @KiraDevX | @zox_z7 | @YO4RU
