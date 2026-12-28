# @KiraDevX
# @zox_z7
# @YO4RU

from packets.uid_codec import EnC_Vr

# @KiraDevX | @zox_z7 | @YO4RU
async def CrEaTe_VarianT(field_number, value):
    # @KiraDevX | @zox_z7 | @YO4RU
    field_header = (field_number << 3) | 0
    return await EnC_Vr(field_header) + await EnC_Vr(value)

# @KiraDevX | @zox_z7 | @YO4RU
async def CrEaTe_LenGTh(field_number, value):
    # @KiraDevX | @zox_z7 | @YO4RU
    field_header = (field_number << 3) | 2
    encoded_value = value.encode() if isinstance(value, str) else value
    return await EnC_Vr(field_header) + await EnC_Vr(len(encoded_value)) + encoded_value

# @KiraDevX | @zox_z7 | @YO4RU
async def CrEaTe_ProTo(fields):
    # @KiraDevX | @zox_z7 | @YO4RU
    packet = bytearray()
    for field, value in fields.items():
        if isinstance(value, dict):
            nested_packet = await CrEaTe_ProTo(value)
            packet.extend(await CrEaTe_LenGTh(field, nested_packet))
        elif isinstance(value, int):
            packet.extend(await CrEaTe_VarianT(field, value))
        elif isinstance(value, str) or isinstance(value, bytes):
            packet.extend(await CrEaTe_LenGTh(field, value))
    return packet

# @KiraDevX | @zox_z7 | @YO4RU
