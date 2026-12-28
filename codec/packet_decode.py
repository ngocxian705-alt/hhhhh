# @KiraDevX
# @zox_z7
# @YO4RU

import json

import urllib3
from protobuf_decoder.protobuf_decoder import Parser

# @KiraDevX | @zox_z7 | @YO4RU
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# @KiraDevX | @zox_z7 | @YO4RU
def Fix_PackEt(parsed_results):
    # @KiraDevX | @zox_z7 | @YO4RU
    result_dict = {}
    for result in parsed_results:
        field_data = {}
        field_data['wire_type'] = result.wire_type
        if result.wire_type == "varint":
            field_data['data'] = result.data
        if result.wire_type == "string":
            field_data['data'] = result.data
        if result.wire_type == "bytes":
            field_data['data'] = result.data
        elif result.wire_type == 'length_delimited':
            field_data["data"] = Fix_PackEt(result.data.results)
        result_dict[result.field] = field_data
    return result_dict

# @KiraDevX | @zox_z7 | @YO4RU
def DeCode_PackEt(input_text):
    # @KiraDevX | @zox_z7 | @YO4RU
    try:
        parsed_results = Parser().parse(input_text)
        parsed_results_objects = parsed_results
        parsed_results_dict = Fix_PackEt(parsed_results_objects)
        json_data = json.dumps(parsed_results_dict)
        return json_data
    except Exception as e:
        print(f"error {e}")
        return None

# @KiraDevX | @zox_z7 | @YO4RU
def _V(b, i):
    # @KiraDevX | @zox_z7 | @YO4RU
    r = s = 0
    while True:
        c = b[i]; i += 1
        r |= (c & 0x7F) << s
        if c < 0x80: break
        s += 7
    return r, i

# @KiraDevX | @zox_z7 | @YO4RU
def PrOtO(hx):
    # @KiraDevX | @zox_z7 | @YO4RU
    b, i, R = bytes.fromhex(hx), 0, {}
    while i < len(b):
        H, i = _V(b, i)
        F, T = H >> 3, H & 7
        if T == 0:
            R[F], i = _V(b, i)
        elif T == 2:
            L, i = _V(b, i)
            S = b[i:i+L]; i += L
            try: R[F] = S.decode()
            except:
                try: R[F] = PrOtO(S.hex())
                except: R[F] = S
        elif T == 5:
            R[F] = int.from_bytes(b[i:i+4], 'little'); i += 4
        else:
            raise ValueError(f'Unknown wire type: {T}')
    return R

# @KiraDevX | @zox_z7 | @YO4RU
def GeT_KEy(obj , target):
    # @KiraDevX | @zox_z7 | @YO4RU
    values = []
    # @KiraDevX | @zox_z7 | @YO4RU
    def collect(o):
        # @KiraDevX | @zox_z7 | @YO4RU
        if isinstance(o, dict):
            for k, v in o.items():
                if k == target:
                    values.append(v)
                collect(v)
        elif isinstance(o, list):
            for v in o:
                collect(v)
    collect(obj)
    return values[-1] if values else None

# @KiraDevX | @zox_z7 | @YO4RU
