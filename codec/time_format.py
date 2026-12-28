# @KiraDevX
# @zox_z7
# @YO4RU

from datetime import datetime

# @KiraDevX | @zox_z7 | @YO4RU
def GeT_Time(timestamp):
    # @KiraDevX | @zox_z7 | @YO4RU
    last_login = datetime.fromtimestamp(timestamp)
    now = datetime.now()
    diff = now - last_login   
    d = diff.days
    h, rem = divmod(diff.seconds, 3600)
    m, s = divmod(rem, 60)    
    return d, h, m, s

# @KiraDevX | @zox_z7 | @YO4RU
