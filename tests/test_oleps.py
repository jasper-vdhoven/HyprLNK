import datetime
import io
import uuid

from hyprlnk.c_lnk import c_lnk
from hyprlnk.ole.oleps import parse_typed_property_value_int


class TestOLEPS:
    def test_typed_property_value_i2(self):
        """
        Test parsing of a VT_I2 contained within a TypedPropertyValueIntegerName of type VT_I2
        :return:
        """

        """
        Test data
        00000000  11 00 00 00 06 00 00 00  00 02 00 00 00 ff 00 00   ................
        00000010  00                                                 .
        """
        test_data = io.BytesIO(
            bytearray(
                b"\x11\x00\x00\x00\x06\x00\x00\x00\x00\x02\x00\x00\x00\xff\x00\x00\x00"
            )
        )
        item = c_lnk.SerialisedPropertyValueIntegerName(test_data)
        result = parse_typed_property_value_int(c_lnk=c_lnk, property_value=item)
        assert isinstance(result, int)
        assert result == 255

    def test_typed_property_value_bstr(self):
        """
        Tests parsing of a VT_BSTR contained within a TypedPropertyValueIntegerName of type VT_BSTR
        :return:
        """

        """
        Test data
        00000000  31 00 00 00 05 00 00 00  00 08 00 00 00 20 00 00   1............ ..
        00000010  00 61 00 70 00 70 00 2e  00 73 00 6f 00 6d 00 7a   .a.p.p...s.o.m.z
        00000020  00 61 00 2e 00 73 00 61  00 79 00 61 00 61 00 00   .a...s.a.y.a.a..
        00000030  00                                                 .
        """
        test_data = io.BytesIO(
            bytearray(
                b"\x31\x00\x00\x00\x05\x00\x00\x00\x00\x08\x00\x00\x00\x20\x00\x00\x00\x61\x00\x70\x00\x70\x00\x2e\x00\x73\x00\x6f\x00\x6d\x00\x7a\x00\x61\x00\x2e\x00\x73\x00\x61\x00\x79\x00\x61\x00\x61\x00\x00\x00"
            )
        )
        item = c_lnk.SerialisedPropertyValueIntegerName(test_data)
        result = parse_typed_property_value_int(c_lnk=c_lnk, property_value=item)

        assert result.CountCharacters == 32
        assert (
            result.String
            == b"\x00\x00a\x00p\x00p\x00.\x00s\x00o\x00m\x00z\x00a\x00.\x00s\x00a\x00y\x00a\x00a\x00"
        )

    def test_typed_property_value_bool_true(self):
        """

        :return:
        """

        """
        Test data:
        00000000  11 00 00 00 03 00 00 00  00 0b 00 00 00 ff ff 00   ................
        00000010  00                                                 .
        """
        test_data = io.BytesIO(
            bytearray(
                b"\x11\x00\x00\x00\x03\x00\x00\x00\x00\x0b\x00\x00\x00\xff\xff\x00\x00"
            )
        )
        item = c_lnk.SerialisedPropertyValueIntegerName(test_data)
        result = parse_typed_property_value_int(c_lnk=c_lnk, property_value=item)
        assert isinstance(result, bool)
        assert result is True

    def test_typed_property_value_bool_false(self):
        """

        :return:
        """

        """
        Test data:
        00000000  11 00 00 00 03 00 00 00  00 0b 00 00 00 00 00 00   ................
        00000010  00                                                 .
        """
        test_data = io.BytesIO(
            bytearray(
                b"\x11\x00\x00\x00\x03\x00\x00\x00\x00\x0b\x00\x00\x00\x00\x00\x00\x00"
            )
        )
        item = c_lnk.SerialisedPropertyValueIntegerName(test_data)
        result = parse_typed_property_value_int(c_lnk=c_lnk, property_value=item)
        assert isinstance(result, bool)
        assert result is False

    def test_typed_property_value_ui4(self):
        """

        :return:
        """

        """
        Test data:
        00000000  11 00 00 00 09 00 00 00  00 13 00 00 00 ff ff ff   ................
        00000010  ff                                                 .
        """
        test_data = io.BytesIO(
            bytearray(
                b"\x11\x00\x00\x00\x09\x00\x00\x00\x00\x13\x00\x00\x00\xff\xff\xff\xff"
            )
        )
        item = c_lnk.SerialisedPropertyValueIntegerName(test_data)
        result = parse_typed_property_value_int(c_lnk=c_lnk, property_value=item)
        assert isinstance(result, int)
        assert result == 4294967295

    def test_typed_property_value_ui8(self):
        """

        :return:
        """

        """
        Test data:
        00000000  15 00 00 00 0c 00 00 00  00 15 00 00 00 00 56 09   ..............V.
        00000010  00 00 00 00 00                                     .....
        """
        test_data = io.BytesIO(
            bytearray(
                b"\x15\x00\x00\x00\x0c\x00\x00\x00\x00\x15\x00\x00\x00\x00\x56\x09\x00\x00\x00\x00\x00"
            )
        )
        item = c_lnk.SerialisedPropertyValueIntegerName(test_data)
        result = parse_typed_property_value_int(c_lnk=c_lnk, property_value=item)
        assert isinstance(result, int)
        assert result == 611840

    def test_typed_property_value_lpstr(self):
        """
        Tests parsing of an LP STR contained within a TypedPropertyValueIntegerName of type VT_LPSTR
        :return:
        """

        """
        Test data:
        00000000  6d 00 00 00 04 00 00 00  00 1f 00 00 00 2e 00 00   m...............
        00000010  00 53 00 2d 00 31 00 2d  00 35 00 2d 00 32 00 31   .S.-.1.-.5.-.2.1
        00000020  00 2d 00 34 00 30 00 30  00 35 00 38 00 30 00 31   .-.4.0.0.5.8.0.1
        00000030  00 36 00 36 00 39 00 2d  00 32 00 35 00 39 00 38   .6.6.9.-.2.5.9.8
        00000040  00 35 00 37 00 34 00 35  00 39 00 34 00 2d 00 36   .5.7.4.5.9.4.-.6
        00000050  00 30 00 32 00 33 00 35  00 35 00 34 00 32 00 36   .0.2.3.5.5.4.2.6
        00000060  00 2d 00 31 00 30 00 30  00 31 00 00 00            .-.1.0.0.1...
        """
        test_data = io.BytesIO(
            bytearray(
                b"\x6d\x00\x00\x00\x04\x00\x00\x00\x00\x1f\x00\x00\x00\x2e\x00\x00\x00\x53\x00\x2d\x00\x31\x00\x2d\x00\x35\x00\x2d\x00\x32\x00\x31\x00\x2d\x00\x34\x00\x30\x00\x30\x00\x35\x00\x38\x00\x30\x00\x31\x00\x36\x00\x36\x00\x39\x00\x2d\x00\x32\x00\x35\x00\x39\x00\x38\x00\x35\x00\x37\x00\x34\x00\x35\x00\x39\x00\x34\x00\x2d\x00\x36\x00\x30\x00\x32\x00\x33\x00\x35\x00\x35\x00\x34\x00\x32\x00\x36\x00\x2d\x00\x31\x00\x30\x00\x30\x00\x31\x00\x00\x00"
            )
        )
        item = c_lnk.SerialisedPropertyValueIntegerName(test_data)
        result = parse_typed_property_value_int(c_lnk=c_lnk, property_value=item)

        assert result == "S-1-5-21-4005801669-2598574594-602355426-1001\x00"

        assert 1

    # TODO: add unit test for FILETIME TypedPropertyValueIntegerName
    def test_typed_property_value_filetime(self):
        """

        :return:
        """

        """
        Test data:
        00000000  15 00 00 00 0f 00 00 00  00 40 00 00 00 00 a3 a1   .........@......
        00000010  2c a2 c2 d7 01                                     ,....
        """
        test_data = io.BytesIO(
            bytearray(
                b"\x15\x00\x00\x00\x0f\x00\x00\x00\x00\x40\x00\x00\x00\x00\xa3\xa1\x2c\xa2\xc2\xd7\x01"
            )
        )
        item = c_lnk.SerialisedPropertyValueIntegerName(test_data)
        result = parse_typed_property_value_int(c_lnk=c_lnk, property_value=item)
        assert isinstance(result, datetime.datetime)
        assert result.strftime("%c") == "Sat Oct 16 15:26:22 2021"

    def test_typed_property_value_uuid(self):
        """
        Tests parsing of a UUID contained within a TypedPropertyValueIntegerName of type VT_CLSID
        :return:
        """

        """
        Test data:
        00000000  1d 00 00 00 68 00 00 00  00 48 00 00 00 4a 6c c2   ....h....H...Jl.
        00000010  79 00 00 00 00 00 00 30  03 00 00 00 00            y......0.....
        """

        test_data = io.BytesIO(
            bytearray(
                b"\x1d\x00\x00\x00\x68\x00\x00\x00\x00\x48\x00\x00\x00\x4a\x6c\xc2\x79\x00\x00\x00\x00\x00\x00\x30\x03\x00\x00\x00\x00"
            )
        )
        item = c_lnk.SerialisedPropertyValueIntegerName(test_data)
        result = parse_typed_property_value_int(c_lnk=c_lnk, property_value=item)
        assert result == uuid.UUID("4a6cc279-0000-0000-0000-300300000000")
