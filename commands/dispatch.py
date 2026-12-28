# @KiraDevX
# @zox_z7
# @YO4RU

from commands.squad import handle_squad_6, handle_squad_5, handle_join
from commands.ghost import handle_ghost
from commands.lag import handle_lag
from commands.msg import handle_msg
from commands.spam import handle_spm, handle_stp
from commands.exit import handle_exit
from commands.info import handle_info
from commands.check import handle_check
from commands.bio import handle_changebio, handle_bio
from commands.help_admin import handle_welcome, handle_admin, handle_help

# @KiraDevX | @zox_z7 | @YO4RU
async def dispatch_command(response, uid, chat_id, XX, inPuTMsG, inPuTMsGRaw, key, iv, region):
    # @KiraDevX | @zox_z7 | @YO4RU
    if await handle_squad_6(response, uid, chat_id, XX, inPuTMsG, inPuTMsGRaw, key, iv, region):
        return True
    if await handle_squad_5(response, uid, chat_id, XX, inPuTMsG, inPuTMsGRaw, key, iv, region):
        return True
    if await handle_join(response, uid, chat_id, XX, inPuTMsG, inPuTMsGRaw, key, iv, region):
        return True
    if await handle_ghost(response, uid, chat_id, XX, inPuTMsG, inPuTMsGRaw, key, iv, region):
        return True
    if await handle_lag(response, uid, chat_id, XX, inPuTMsG, inPuTMsGRaw, key, iv, region):
        return True
    if await handle_msg(response, uid, chat_id, XX, inPuTMsG, inPuTMsGRaw, key, iv, region):
        return True
    if await handle_spm(response, uid, chat_id, XX, inPuTMsG, inPuTMsGRaw, key, iv, region):
        return True
    if await handle_stp(response, uid, chat_id, XX, inPuTMsG, inPuTMsGRaw, key, iv, region):
        return True
    if await handle_exit(response, uid, chat_id, XX, inPuTMsG, inPuTMsGRaw, key, iv, region):
        return True
    if await handle_info(response, uid, chat_id, XX, inPuTMsG, inPuTMsGRaw, key, iv, region):
        return True
    if await handle_check(response, uid, chat_id, XX, inPuTMsG, inPuTMsGRaw, key, iv, region):
        return True
    if await handle_changebio(response, uid, chat_id, XX, inPuTMsG, inPuTMsGRaw, key, iv, region):
        return True
    if await handle_bio(response, uid, chat_id, XX, inPuTMsG, inPuTMsGRaw, key, iv, region):
        return True
    if await handle_welcome(response, uid, chat_id, XX, inPuTMsG, inPuTMsGRaw, key, iv, region):
        return True
    if await handle_admin(response, uid, chat_id, XX, inPuTMsG, inPuTMsGRaw, key, iv, region):
        return True
    if await handle_help(response, uid, chat_id, XX, inPuTMsG, inPuTMsGRaw, key, iv, region):
        return True
    return False

# @KiraDevX | @zox_z7 | @YO4RU
