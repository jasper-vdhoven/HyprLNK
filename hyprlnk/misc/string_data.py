from dissect.cstruct import u16

from hyprlnk.utils.strings import parse_char16_string_struct, parse_char_string_struct


def parse_string_data(fh, link_flags):
    """
    Parse the LNK string data section

    :param fh: a file handle-like object with a buffer of bytes to parse.
    :param link_flags: Parsed LNK header link flags.
    :return:
    """

    string_data_items = {}
    curr_pos = fh.tell()
    try:
        if link_flags.HasName == 1:
            curr_pos = fh.tell()
            _ = u16(fh.read(2))
            start_bytes = fh.read(2)

            if start_bytes[1] != 0:
                fh.seek(curr_pos)
                string_data_items["STRING_NAME"] = parse_char_string_struct(buf=fh)
            else:
                fh.seek(curr_pos)
                string_data_items["STRING_NAME"] = parse_char16_string_struct(buf=fh)

            print(f"\tNAME_STRING Decoded Data: '{string_data_items['STRING_NAME']}'")

        if link_flags.HasRelativePath == 1:
            curr_pos = fh.tell()
            _ = u16(fh.read(2))
            start_bytes = fh.read(2)

            if start_bytes[1] != 0:
                fh.seek(curr_pos)
                string_data_items["RELATIVE_PATH"] = parse_char_string_struct(buf=fh)
            else:
                fh.seek(curr_pos)
                string_data_items["RELATIVE_PATH"] = parse_char16_string_struct(buf=fh)
            print(
                f"\tRELATIVE_PATH Decoded data: '{string_data_items['RELATIVE_PATH']}'"
            )

        if link_flags.HasWorkingDir == 1:
            curr_pos = fh.tell()
            _ = u16(fh.read(2))
            start_bytes = fh.read(2)

            if start_bytes[1] != 0:
                fh.seek(curr_pos)
                string_data_items["WORKING_DIR"] = parse_char_string_struct(fh)
            else:
                fh.seek(curr_pos)
                string_data_items["WORKING_DIR"] = parse_char16_string_struct(fh)
            print(f"\tDecoded working directory: {string_data_items['WORKING_DIR']}")

        if link_flags.HasArguments == 1:
            curr_pos = fh.tell()
            _ = u16(fh.read(2))
            start_bytes = fh.read(2)

            if start_bytes[1] != 0:
                fh.seek(curr_pos)
                string_data_items["COMMAND_LINE_ARGUMENTS"] = parse_char_string_struct(
                    buf=fh
                )
            else:
                fh.seek(curr_pos)
                string_data_items["COMMAND_LINE_ARGUMENTS"] = (
                    parse_char16_string_struct(buf=fh)
                )

            clean_str = string_data_items["COMMAND_LINE_ARGUMENTS"].strip("\x20\x00")
            print(f"\tCOMMAND_LINE_ARGUMENTS Decoded data: '{clean_str}'")

        if link_flags.HasIconLocation == 1:
            curr_pos = fh.tell()
            _ = u16(fh.read(2))
            start_bytes = fh.read(2)

            if start_bytes[1] != 0:
                fh.seek(curr_pos)
                string_data_items["ICON_LOCATION"] = parse_char_string_struct(buf=fh)
            else:
                fh.seek(curr_pos)
                string_data_items["ICON_LOCATION"] = parse_char16_string_struct(buf=fh)

            print(
                f"\tICON_LOCATION Decoded data: '{string_data_items['ICON_LOCATION']}'"
            )

        if len(string_data_items) == 0:
            print("\tNo string data present in LNK")
    except EOFError as e:
        print(f"\tEOFError!: {e}")
        print(f"\tResetting file offset back to: {curr_pos}")
        fh.seek(curr_pos)

    return string_data_items
