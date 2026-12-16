import datetime
import io
import uuid

from dissect.cstruct import u32

from hyprlnk.utils.conv_epoch import convert_filetime_to_datetime
from hyprlnk.utils.parse_uuid import parse_uuid_from_bytes
from hyprlnk.utils.strings import parse_char16_string_with_len


class TestUtils:
    def test_parse_uuid_from_bytes(self):
        """
        Parse a UUID from a bytes object containing a UUID/ CLSID
        :return:
        """
        test_data = bytes(
            b"\x4a\x6c\xc2\x79\x00\x00\x00\x00\x00\x00\x30\x03\x00\x00\x00\x00"
        )
        result = parse_uuid_from_bytes(test_data)
        assert isinstance(result, uuid.UUID)
        assert result == uuid.UUID("4a6cc279-0000-0000-0000-300300000000")

    def test_parse_char16_correct_length(self):
        """
        Parse a char16 string with correct, multiple of 4 string length from a bytearray.
        :return:
        """

        """
        Test data:
        00000000  2e 00 00 00 53 00 2d 00  31 00 2d 00 35 00 2d 00   ....S.-.1.-.5.-.
        00000010  32 00 31 00 2d 00 34 00  30 00 30 00 35 00 38 00   2.1.-.4.0.0.5.8.
        00000020  30 00 31 00 36 00 36 00  39 00 2d 00 32 00 35 00   0.1.6.6.9.-.2.5.
        00000030  39 00 38 00 35 00 37 00  34 00 35 00 39 00 34 00   9.8.5.7.4.5.9.4.
        00000040  2d 00 36 00 30 00 32 00  33 00 35 00 35 00 34 00   -.6.0.2.3.5.5.4.
        00000050  32 00 36 00 2d 00 31 00  30 00 30 00 31 00 00 00   2.6.-.1.0.0.1...
        """

        test_data = io.BytesIO(
            bytearray(
                b"\x2e\x00\x00\x00\x53\x00\x2d\x00\x31\x00\x2d\x00\x35\x00\x2d\x00\x32\x00\x31\x00\x2d\x00\x34\x00\x30\x00\x30\x00\x35\x00\x38\x00\x30\x00\x31\x00\x36\x00\x36\x00\x39\x00\x2d\x00\x32\x00\x35\x00\x39\x00\x38\x00\x35\x00\x37\x00\x34\x00\x35\x00\x39\x00\x34\x00\x2d\x00\x36\x00\x30\x00\x32\x00\x33\x00\x35\x00\x35\x00\x34\x00\x32\x00\x36\x00\x2d\x00\x31\x00\x30\x00\x30\x00\x31\x00\x00\x00"
            )
        )
        string_len = u32(test_data.read(4), endian="little")
        result = parse_char16_string_with_len(test_data, string_len * 2)
        assert isinstance(result, str)
        assert string_len == 46
        assert result == "S-1-5-21-4005801669-2598574594-602355426-1001\x00"

    def test_filetime_to_datetime(self):
        test_data = 134273625700000000
        result = convert_filetime_to_datetime(test_data)
        assert isinstance(result, datetime.datetime)
        assert result.strftime("%c") == "Wed Jul  1 06:56:10 2026"
