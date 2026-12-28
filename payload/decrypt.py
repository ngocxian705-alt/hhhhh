# @KiraDevX
# @zox_z7
# @YO4RU

from Pb2 import MajoRLoGinrEs_pb2, PorTs_pb2

# @KiraDevX | @zox_z7 | @YO4RU
async def DecRypTMajoRLoGin(response):
    # @KiraDevX | @zox_z7 | @YO4RU
    for offset in range(min(150, len(response))):
        # @KiraDevX | @zox_z7 | @YO4RU
        try:
            proto = MajoRLoGinrEs_pb2.MajorLoginRes()
            proto.ParseFromString(response[offset:])
            if proto.account_uid > 0 and proto.token:
                return proto
        except Exception:
            continue
    raise ValueError('MajorLogin response parse failed')

# @KiraDevX | @zox_z7 | @YO4RU
async def DecRypTLoGinDaTa(data):
    # @KiraDevX | @zox_z7 | @YO4RU
    for offset in range(min(150, len(data))):
        # @KiraDevX | @zox_z7 | @YO4RU
        try:
            proto = PorTs_pb2.GetLoginData()
            proto.ParseFromString(data[offset:])
            if proto.Online_IP_Port and ':' in proto.Online_IP_Port:
                return proto
        except Exception:
            continue
    raise ValueError('GetLoginData response parse failed')

# @KiraDevX | @zox_z7 | @YO4RU
