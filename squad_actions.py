# @KiraDevX
# @zox_z7
# @YO4RU

import asyncio
import random
from codec import ExitSq, JoinSq, MsqSq, OpenCh
from design import get_random_color
from messaging import SEndPacKeT
from packets import CrEaTe_ProTo, GeneRaTePk, xBunnEr
from state import state

# @KiraDevX | @zox_z7 | @YO4RU
async def SPamSq(Uid, K, V):
    # @KiraDevX | @zox_z7 | @YO4RU
    bunner = await xBunnEr()
    fields = {
        1: 33,
        2: {
            1: int(Uid),
            2: 'ME',
            3: 1,
            4: 1,
            7: 330,
            8: 19459,
            9: 100,
            12: 1,
            16: 1,
            17: {2: 94, 6: 11, 8: '1.135.3', 9: 3, 10: 2},
            18: 201,
            23: {2: 1, 3: 1},
            24: bunner,
            26: {},
            28: {}
        }
    }
    return await GeneRaTePk((await CrEaTe_ProTo(fields)).hex(), '0515', K, V)

# @KiraDevX | @zox_z7 | @YO4RU
async def SPamSqForSpm(Uid, K, V):
    # @KiraDevX | @zox_z7 | @YO4RU
    same_value = random.choice([4096, 16384, 8192])
    fields = {
        1: 33,
        2: {
            1: int(Uid),
            2: "ME",
            3: 1,
            4: 1,
            5: bytes([1, 7, 9, 10, 11, 18, 25, 26, 32]),
            6: "iG:[C][B][FF0000] @KiraDevX",
            7: 330,
            8: 1000,
            10: "ME",
            11: bytes([49, 97, 99, 52, 98, 56, 48, 101, 99, 102, 48, 52, 55, 56,
            97, 52, 52, 50, 48, 51, 98, 102, 56, 102, 97, 99, 54, 49, 50, 48, 102, 53]),
            12: 1,
            13: int(Uid),
            14: {
                1: 2203434355,
                2: 8,
                3: "\u0010\u0015\b\n\u000b\u0013\f\u000f\u0011\u0004\u0007\u0002\u0003\r\u000e\u0012\u0001\u0005\u0006"
            },
            16: 1,
            17: 1,
            18: 312,
            19: 46,
            23: bytes([16, 1, 24, 1]),
            24: await xBunnEr(),
            26: "",
            28: "",
            31: {
                1: 1,
                2: same_value
            },
            32: same_value,
            34: {
                1: int(Uid),
                2: 8,
                3: bytes([15,6,21,8,10,11,19,12,17,4,14,20,7,2,1,5,16,3,13,18])
            }
        },
        10: "en",
        13: {
            2: 1,
            3: 1
        }
    }
    data = await CrEaTe_ProTo(fields)
    return await GeneRaTePk(data.hex(), '0515', K, V)

# @KiraDevX | @zox_z7 | @YO4RU
async def JoinSq_original(code, K, V):
    # @KiraDevX | @zox_z7 | @YO4RU
    skinz = {
        1: 4,
        2: {
            4: "\u0001\u0007\t\n\u000b\u0012\u0019 '",
            5: str(code),
            6: 6,
            8: 1,
            9: {
                1: "08FFF3BE903F27DF0203110111110000006B0003006800169194106F13CF106E4676251411010404dfe9e8b5ca3ca4f96a3119c00000004f03060301cacfa16d",
                2: 130,
                3: "tY_S\u0013\b\u0001M\u0002\u0000T\u0000\u0005\u000e\b\t\u0002\u0000\u0003U\u0003\u0001V\u000fR\u000e\tRQ\u0002\u0004\u0005US\u0003XS\u0005\u0001\u0002\u0011\u0001\u0002JuTAEN\u001e\u0002\u001c\u0002\u001f\u0013\b\u0003M\u001cDbz_Q@}p_QOgsC\u001dYVI\u0004UAAj_ga\u0004\u0012\u0000K\u001d\u0007_t\u0019b\bCx\u0002UeGat\u001fTTCBLER`\u0006\u0001\r\f\u0012\u0006\u0005N^^\u0002acH~r\u0004_\u0003RO|\u000bcd_@~`Rnqrgh\n\u0015\nL\\Nh\u0000~G\u000et\u0000eb]VQ\u0006t^F[ZIGxCdZD\u000b\u0011\u0002OA~LP@\u000fcSDyATQApaT^{|wa]\\\u0001E\u000f\u0013\nJfxve}\u0004J\u0003c{YL\u0007^^yDYQf\bhe\u0005_wg\r\u0010\u0007\bEHpX@||\u0002Z\\uTGyA\u0001JP\u0005t~VkTE\u0000J\\\u000b\u0013\nMr\u0018zTzK}qE]vnvwROuheYvwduvQ\r\u001a\u0005M\u0006z\u001dfXfzvHFc~dXUz}O\u001aB\u0005t\u0002i\u001co_\u0004\u0012\u0003\u0007J\u0006b\u0003\u000eqlfvbEstgu~wB\u0001v@`yI\u0002ZPx\f\u0014\u0003NR\u0002yBZvuD_cd\u0004q]lH]\u0007bD}pCe\t\u0004t\n",
                4: "w^_R",
                6: 11,
                7: "\u0014\u0004aqrg\u0015\u0013",
                8: "1.135.3",
                9: 3,
                10: 2,
                11: "\u0003bbSQ6wxegh9qAdV2KyoVleA17yPmYF+yTnOrl+JMknmppeUBe5ZsiHueP2mZZ4KOs6b2Ail1S9z3qIeU9hGFZ2M6PP39/zjIc/RFVPAkgDagySswMVmYaPhkzU5IqNPow2843fyQUz9xI10NdMhl1WiI4Y6wCXBotiUS9wSgujQ4j0fWXUyklCxBWo8r27hyoGSVrPdTPXFMnJJpPRRFFmWqc3fWvMg+BNfxSRJOZRSrkzG0nNvSIJ4uZB2pqAlHIPEYx7bI6zsgwUVDiLZJKTUTyuCGbOd1DegDUFfazFesTG1LJknT5WhgzCsrBIy+f2l+LeJe5DW7wEwNaHambM7ECXcJcLIhB9kJJsW0tFvXkk3HSdcQ8N1K6wjSKWhpkW0kV8Zrjj0jkhS/7AZ6T9GJRIA827YDtTorBvbx1UkXjYrqYI1nSa2GaMexGnqlurc5DE3v1R+mUBI9GqmjEPgTSYVBxyeCdQMHaMXGtspAhvkiO84ToU87sP45pylDEfFOVoc/rcmdzWeqlYPsv6txKRtIHcb0cO+MoVShoU8ZUVRDF3znbqzVrscPIfplBaa79lwvQqzRubLl9XY="
            },
            11: {
                1: "Kira",
                2: 281,
                3: "ME"
            },
            13: "fr",
            16: "7OR\u0019",
            20: "\b\u0015",
            27: "\bH\u0010\u0003"
        }
    }
    proto_data = await CrEaTe_ProTo(skinz)
    return await GeneRaTePk(proto_data.hex(), '0515', K, V)

# @KiraDevX | @zox_z7 | @YO4RU
async def GhostPakcet(player_id, nm, secret_code, key, iv):
    # @KiraDevX | @zox_z7 | @YO4RU
    fields = {
        1: 61,
        2: {
            1: int(player_id),
            2: {
                1: int(player_id),
                2: 1159,
                3: f"[b][c]{get_random_color()}{nm}",
                5: 12,
                6: 999,
                7: 1,
                8: {
                    2: 1,
                    3: 1,
                },
                9: 3,
            },
            3: secret_code,
        },
    }
    proto_data = await CrEaTe_ProTo(fields)
    return await GeneRaTePk(proto_data.hex(), '0515', key, iv)

# @KiraDevX | @zox_z7 | @YO4RU
async def KiraLag(K, I):
    # @KiraDevX | @zox_z7 | @YO4RU
    fields = {
        1: 15,
        2: {
            1: 804266360,
            2: 1
        }
    }
    return await GeneRaTePk((await CrEaTe_ProTo(fields)).hex(), '0515', K, I)

# @KiraDevX | @zox_z7 | @YO4RU
async def get_squad_info(teamcode, key, iv):
    # @KiraDevX | @zox_z7 | @YO4RU
    state.pending_ghost_future = asyncio.Future()
    join_pkt = JoinSq(teamcode, key, iv)   
    await SEndPacKeT(state.whisper_writer, state.online_writer, 'OnLine', join_pkt)
    try:
        await asyncio.wait_for(state.pending_ghost_future, timeout=8.0)
        return state.ghost_team_id, state.ghost_squad_code
    except asyncio.TimeoutError:
        return None, None
    finally:
        state.pending_ghost_future = None

# @KiraDevX | @zox_z7 | @YO4RU
async def send_spam_messages(team_id, sq, message, key, iv, count=50, delay=0.2):
    # @KiraDevX | @zox_z7 | @YO4RU
    open_pkt = OpenCh(team_id, sq, key, iv)   
    await SEndPacKeT(state.whisper_writer, state.online_writer, 'ChaT', open_pkt)
    await asyncio.sleep(0.5)
    for i in range(count):
        msg_pkt = MsqSq(message, team_id, key, iv)   
        await SEndPacKeT(state.whisper_writer, state.online_writer, 'ChaT', msg_pkt)
        await asyncio.sleep(delay)
    exit_pkt = ExitSq('000000', key, iv)   
    await SEndPacKeT(state.whisper_writer, state.online_writer, 'OnLine', exit_pkt)

# @KiraDevX | @zox_z7 | @YO4RU
async def GenJoinSquadsPacket(squad_code, key, iv):
    # @KiraDevX | @zox_z7 | @YO4RU
    return await JoinSq_original(squad_code, key, iv)

# @KiraDevX | @zox_z7 | @YO4RU
