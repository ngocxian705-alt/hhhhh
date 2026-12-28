# @KiraDevX
# @zox_z7
# @YO4RU

import random
import time
from threading import Thread

import requests

# @KiraDevX | @zox_z7 | @YO4RU
def ToK():
    # @KiraDevX | @zox_z7 | @YO4RU
    while True:
        try:
            r = requests.get('https://tokens-asfufvfshnfkhvbb.francecentral-01.azurewebsites.net/ReQuesT?&type=ToKens')
            t = r.text
            i = t.find("ToKens : [")
            if i != -1:
                j = t.find("]", i)
                L = [x.strip(" '\"") for x in t[i+11:j].split(',') if x.strip()]
                if L:
                    with open("token.txt", "w") as f:
                        f.write(random.choice(L))
        except: pass
        time.sleep(5 * 60 * 60)

# @KiraDevX | @zox_z7 | @YO4RU
def GeTToK():  
    # @KiraDevX | @zox_z7 | @YO4RU
    with open("token.txt") as f: return f.read().strip()

# @KiraDevX | @zox_z7 | @YO4RU
# @KiraDevX | @zox_z7 | @YO4RU
Thread(target=ToK, daemon=True).start()

# @KiraDevX | @zox_z7 | @YO4RU
