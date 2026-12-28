# @KiraDevX
# @zox_z7
# @YO4RU

# @KiraDevX | @zox_z7 | @YO4RU
def _pb_varint(n):
    # @KiraDevX | @zox_z7 | @YO4RU
    out = bytearray()
    while True:
        b = n & 0x7F
        n >>= 7
        if n:
            b |= 0x80
        out.append(b)
        if not n:
            break
    return bytes(out)

# @KiraDevX | @zox_z7 | @YO4RU
def _pb_tag(f, wt):
    # @KiraDevX | @zox_z7 | @YO4RU
    return _pb_varint((f << 3) | wt)

# @KiraDevX | @zox_z7 | @YO4RU
def _pb_str_field(f, v):
    # @KiraDevX | @zox_z7 | @YO4RU
    d = v.encode("utf-8") if isinstance(v, str) else bytes(v)
    return _pb_tag(f, 2) + _pb_varint(len(d)) + d

# @KiraDevX | @zox_z7 | @YO4RU
def _pb_int_field(f, v):
    # @KiraDevX | @zox_z7 | @YO4RU
    return _pb_tag(f, 0) + _pb_varint(int(v))

# @KiraDevX | @zox_z7 | @YO4RU
def _pb_msg_field(f, in_):
    # @KiraDevX | @zox_z7 | @YO4RU
    return _pb_tag(f, 2) + _pb_varint(len(in_)) + in_

# @KiraDevX | @zox_z7 | @YO4RU
