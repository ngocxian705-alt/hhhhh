# @KiraDevX
# @zox_z7
# @YO4RU

import json

import urllib3
from protobuf_decoder.protobuf_decoder import Parser

# @KiraDevX | @zox_z7 | @YO4RU
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# @KiraDevX | @zox_z7 | @YO4RU
async def DecodE_HeX(H):
    # @KiraDevX | @zox_z7 | @YO4RU
    R = hex(H) 
    F = str(R)[2:]
    if len(F) == 1: F = "0" + F ; return F
    else: return F

# @KiraDevX | @zox_z7 | @YO4RU
async def Fix_PackEt(parsed_results):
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
            field_data["data"] = await Fix_PackEt(result.data.results)
        result_dict[result.field] = field_data
    return result_dict

# @KiraDevX | @zox_z7 | @YO4RU
async def DeCode_PackEt(input_text):
    # @KiraDevX | @zox_z7 | @YO4RU
    try:
        parsed_results = Parser().parse(input_text)
        parsed_results_objects = parsed_results
        parsed_results_dict = await Fix_PackEt(parsed_results_objects)
        json_data = json.dumps(parsed_results_dict)
        return json_data
    except Exception as e:
        print(f"error {e}")
        return None

# @KiraDevX | @zox_z7 | @YO4RU
