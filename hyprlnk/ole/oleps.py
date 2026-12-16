import io

from dissect.cstruct import u16, u32, u64

from hyprlnk.utils.conv_epoch import convert_filetime_to_datetime
from hyprlnk.utils.parse_uuid import parse_uuid_from_bytes
from hyprlnk.utils.strings import parse_char16_string_with_len


def parse_typed_property_value_int(c_lnk, property_value):
    match property_value.Value.Type.value:
        case 2:
            print("\t\tType is I2")
            pseudo_fh = io.BytesIO(bytearray(property_value.Data))
            return u16(pseudo_fh.read(2), endian="little", sign=True)
        case 8:
            print("\t\tType is BSTR")
            pseudo_fh = io.BytesIO(bytearray(property_value.Data))
            code_page = c_lnk.String(pseudo_fh)
            print(f"\t\tParsed string: '{code_page.String.decode('utf-16')}'")
            return code_page
        case 11:
            print("\t\tType is BOOL")
            return property_value.Data[:2] == [255, 255]
        case 19:
            print("\t\tType is UI4")
            pseudo_fh = io.BytesIO(bytearray(property_value.Data))
            return u32(pseudo_fh.read(4), endian="little", sign=False)
        case 21:
            print("\t\tType is UI8")
            pseudo_fh = io.BytesIO(bytearray(property_value.Data))
            return u64(pseudo_fh.read(8), endian="little", sign=False)
        case 30:
            print("\t\tType is STR")
            return ""
        case 31:
            print("\t\tType is LP STR")
            pseudo_fh = io.BytesIO(bytearray(property_value.Data))
            # String length has to be multiplied by two (2) as it is a char16, rather than char
            string_len = u32(pseudo_fh.read(4), endian="little", sign=False)
            parsed_data = parse_char16_string_with_len(
                fh=pseudo_fh, length=string_len * 2
            )
            return parsed_data
        case 64:
            print("\t\tType is FILETIME")
            return convert_filetime_to_datetime(
                file_time=int.from_bytes(bytes=property_value.Data, byteorder="little")
            )
        case 72:
            return parse_uuid_from_bytes(bytes(property_value.Data))
        case _:
            print(
                f"\t\tProperty type '{property_value.Value.Type.name}' not yet supported"
            )
            return ""
