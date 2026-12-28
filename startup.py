# @KiraDevX
# @zox_z7
# @YO4RU

import asyncio

import api.token_thread
from account import load_account
from api.emote import equie_emote
from auth import GeNeRaTeAccEss, GetLoginData, InspectToken, MajorLogin, PingLogin, xAuThSTarTuP
from cfonts import render
from connections.chat import TcPChaT
from connections.online import TcPOnLine
from payload import DecRypTLoGinDaTa, DecRypTMajoRLoGin, EncRypTGetLoginData, EncRypTMajoRLoGin
from state import state

# @KiraDevX | @zox_z7 | @YO4RU
async def MaiiiinE():
    # @KiraDevX | @zox_z7 | @YO4RU
    account = load_account()
    if not account:
        return None
    Uid, Pw = account
    open_id, access_token = await GeNeRaTeAccEss(Uid, Pw)
    if not open_id or not access_token: print("Error - Could not get access token!"); return None
    platform_id = 2
    PyL = await EncRypTMajoRLoGin(open_id, access_token, platform_id)
    MajoRLoGinResPonsE = await MajorLogin(PyL)
    if not MajoRLoGinResPonsE:
        try:
            platform_id = await InspectToken(access_token)
        except:
            platform_id = 2
        PyL = await EncRypTMajoRLoGin(open_id, access_token, platform_id)
        MajoRLoGinResPonsE = await MajorLogin(PyL)
        if not MajoRLoGinResPonsE: print("Error - Account is banned or not created!"); return None
    MajoRLoGinauTh = await DecRypTMajoRLoGin(MajoRLoGinResPonsE)
    UrL = MajoRLoGinauTh.url
    print(UrL)
    state.region = MajoRLoGinauTh.region
    state.ToKen = MajoRLoGinauTh.token
    TarGeT = MajoRLoGinauTh.account_uid
    state.bot_uid = TarGeT
    key = MajoRLoGinauTh.key
    iv = MajoRLoGinauTh.iv
    state.key = key
    state.iv = iv
    timestamp = MajoRLoGinauTh.timestamp
    await PingLogin()
    PyL2 = await EncRypTGetLoginData(open_id, access_token, platform_id)
    LoGinDaTa = await GetLoginData(UrL, PyL2, state.ToKen)
    if not LoGinDaTa: print("Error - Could not get port from login data!"); return None
    LoGinDaTaUncRypTinG = await DecRypTLoGinDaTa(LoGinDaTa)
    try:
        state.clan_id = int(LoGinDaTaUncRypTinG.Clan_ID) if LoGinDaTaUncRypTinG.Clan_ID else None
    except Exception:
        state.clan_id = None
    OnLinePorTs = LoGinDaTaUncRypTinG.Online_IP_Port
    ChaTPorTs = LoGinDaTaUncRypTinG.AccountIP_Port
    if ':' not in OnLinePorTs:
        OnLinePorTs = "0.0.0.0:0"
    if ':' not in ChaTPorTs:
        ChaTPorTs = "0.0.0.0:0"
    OnLineiP, OnLineporT = OnLinePorTs.split(":")
    ChaTiP, ChaTporT = ChaTPorTs.split(":")
    acc_name = LoGinDaTaUncRypTinG.AccountName
    print(f'Token received (length {len(state.ToKen)})')
    equie_emote(state.ToKen, UrL)
    AutHToKen = await xAuThSTarTuP(int(TarGeT), state.ToKen, int(timestamp), key, iv, chat=True)
    OnLineAutHToKen = await xAuThSTarTuP(int(TarGeT), state.ToKen, int(timestamp), key, iv)
    ready_event = asyncio.Event()
    task1 = asyncio.create_task(TcPChaT(ChaTiP, ChaTporT, AutHToKen, key, iv, LoGinDaTaUncRypTinG, ready_event, state.region))
    await ready_event.wait()
    await asyncio.sleep(1)
    task2 = asyncio.create_task(TcPOnLine(OnLineiP, OnLineporT, key, iv, OnLineAutHToKen))
    print(render('TCP', colors=['white', 'green'], align='center'))
    print('')
    print(f" - Region => {state.region}".format(state.region))
    print(f" - Bot is online, bot id: {TarGeT} | Bot name: {acc_name}\n")
    print(f" - Bot by | Kira TCP ! (:")
    await asyncio.gather(task1, task2)

# @KiraDevX | @zox_z7 | @YO4RU
async def StarTinG():
    # @KiraDevX | @zox_z7 | @YO4RU
    try:
        from web_api import start_web_api
        asyncio.create_task(start_web_api())
    except Exception as e:
        print(f"Web API error: {e}")
    while True:
        try: await asyncio.wait_for(MaiiiinE(), timeout=7 * 60 * 60)
        except asyncio.TimeoutError: print("Token expired! Restarting...")
        except Exception as e: print(f"Error - {e} => Restarting..."); await asyncio.sleep(5)

# @KiraDevX | @zox_z7 | @YO4RU
