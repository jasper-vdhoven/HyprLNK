from dissect.cstruct import u8

from hyprlnk.c_lnk import c_lnk


def parse_nbt_string(fh) -> str:
    """
    Parse a null-byte terminated string from a buffer of bytes.
    Function does not currently support a max length and can reach
    EOF unexpectedly.

    :param fh:
    :return: String containing the null-byte terminated string
    """
    parsed_string = ""
    try:
        while True:
            data = u8(fh.read(1), endian="little")
            if data == 0:
                parsed_string += chr(data)
                if len(parsed_string) % 2 != 0:
                    print("\tNot a nice multiple of two!! Reading an extra char")
                    parsed_string += chr(u8(fh.read(1), endian="little"))
                break
            parsed_string += chr(data)
    except ValueError as e:
        """
        Over reading the buffer is only problematic if the length of our parsed string is 0.
        If we have parsed a string and then encounter this situation, it is likely that there is a mismatch between
        the LNK specification saying that a string should be 16-bit aligned, and the LNK actually adhering to this.
        """
        if len(parsed_string) == 0:
            print(f"!! Encountered ValueError: {e}")
        return parsed_string
    return parsed_string


def parse_char16_string_with_len(fh, length: int) -> str:
    """
    Parse a buffer of bytes representing an array of 16-bit characters into a string representation.

    :param fh: File-like object to read from
    :param length: Length of the buffer to read
    :return: String containing the parsed string
    """

    """
    If Length is zero, this field MUST be zero bytes in length. If Length is
    nonzero, this field MUST be a null-terminated array of 16-bit Unicode characters, followed by zero
    padding to a multiple of 4 bytes. The string represented by this field SHOULD NOT contain
    embedded or additional trailing null characters.
    """
    if length % 4 != 0:
        print(f"\t\tLength must be multiple of 4: {length}!")
        length += length % 4
        print(f"\t\tLength corrected to: {length}")

    parsed_string: str = fh.read(length).decode("utf-16")

    return parsed_string


def parse_char16_string_with_nbt(buf) -> str:
    """
    Parse a buffer of bytes representing 16-bit Unicode characters without a length field until a terminating
    character is reached (\x00\x00).

    :param buf:
    :return:
    """
    parsed_string: str = ""
    while True:
        char: bytes = buf.read(2)
        if char == b"\x00\x00":
            parsed_string += char.decode("utf-16", errors="replace")
            break
        parsed_string += char.decode("utf-16", errors="replace")

    return parsed_string


def parse_char16_string_struct(buf) -> str:
    return c_lnk.StringU16(buf).String.decode("utf-16", errors="ignore")


def parse_char_string_struct(buf) -> str:
    return c_lnk.String(buf).String.decode("ascii", errors="ignore")
