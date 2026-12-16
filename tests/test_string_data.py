import io

import pytest

from hyprlnk.c_lnk import c_lnk
from hyprlnk.misc.string_data import parse_string_data


class TestStringData:
    @pytest.fixture
    def test_data_u16(self):
        return io.BytesIO(
            bytearray(
                b"\x14\x00\x74\x00\x65\x00\x73\x00\x74\x00\x2d\x00\x61\x00\x70\x00\x70\x00\x6c\x00\x69\x00\x63\x00\x61\x00\x74\x00\x69\x00\x6f\x00\x6e\x00\x2e\x00\x65\x00\x78\x00\x65\x00"
            )
        )

    @pytest.fixture
    def test_data(self):
        return io.BytesIO(
            bytearray(
                b"\x14\x00\x74\x65\x73\x74\x2d\x61\x70\x70\x6c\x69\x63\x61\x74\x69\x6f\x6e\x2e\x65\x78\x65"
            )
        )

    def test_has_name_u16(self, test_data_u16):
        link_flags = c_lnk.LinkFlags(
            io.BytesIO(bytearray(b"\x04\x00\x00\x00"))
        )  # only has STRING_NAME set to 1)
        item = parse_string_data(fh=test_data_u16, link_flags=link_flags)

        assert item["STRING_NAME"] == "test-application.exe"
        assert item.get("RELATIVE_PATH", {}) == {}
        assert item.get("WORKING_DIR", {}) == {}
        assert item.get("COMMAND_LINE_ARGUMENTS", {}) == {}
        assert item.get("ICON_LOCATION", {}) == {}

    def test_has_name_ascii(self, test_data):
        link_flags = c_lnk.LinkFlags(
            io.BytesIO(bytearray(b"\x04\x00\x00\x00"))
        )  # only has STRING_NAME set to 1)
        item = parse_string_data(fh=test_data, link_flags=link_flags)

        assert item["STRING_NAME"] == "test-application.exe"
        assert item.get("RELATIVE_PATH", {}) == {}
        assert item.get("WORKING_DIR", {}) == {}
        assert item.get("COMMAND_LINE_ARGUMENTS", {}) == {}
        assert item.get("ICON_LOCATION", {}) == {}

    def test_has_relative_path_u16(self, test_data_u16):
        link_flags = c_lnk.LinkFlags(
            io.BytesIO(bytearray(b"\x08\00\00\00"))
        )  # Only has RELATIVE_PATH set to 1
        item = parse_string_data(fh=test_data_u16, link_flags=link_flags)

        assert item.get("STRING_NAME", {}) == {}
        assert item["RELATIVE_PATH"] == "test-application.exe"
        assert item.get("WORKING_DIR", {}) == {}
        assert item.get("COMMAND_LINE_ARGUMENTS", {}) == {}
        assert item.get("ICON_LOCATION", {}) == {}

    def test_has_relative_path_ascii(self, test_data):
        link_flags = c_lnk.LinkFlags(
            io.BytesIO(bytearray(b"\x08\x00\x00\x00"))
        )  # only has RELATIVE_PATH set to 1)
        item = parse_string_data(fh=test_data, link_flags=link_flags)

        assert item.get("STRING_NAME", {}) == {}
        assert item["RELATIVE_PATH"] == "test-application.exe"
        assert item.get("WORKING_DIR", {}) == {}
        assert item.get("COMMAND_LINE_ARGUMENTS", {}) == {}
        assert item.get("ICON_LOCATION", {}) == {}

    def test_has_working_dir_u16(self, test_data_u16):
        link_flags = c_lnk.LinkFlags(
            io.BytesIO(bytearray(b"\x10\00\00\00"))
        )  # Only has WORKING_DIR set to 1
        item = parse_string_data(fh=test_data_u16, link_flags=link_flags)

        assert item.get("STRING_NAME", {}) == {}
        assert item.get("RELATIVE_PATH", {}) == {}
        assert item["WORKING_DIR"] == "test-application.exe"
        assert item.get("COMMAND_LINE_ARGUMENTS", {}) == {}
        assert item.get("ICON_LOCATION", {}) == {}

    def test_has_working_dir_ascii(self, test_data):
        link_flags = c_lnk.LinkFlags(
            io.BytesIO(bytearray(b"\x10\x00\x00\x00"))
        )  # only has WORKING_DIR set to 1)
        item = parse_string_data(fh=test_data, link_flags=link_flags)

        assert item.get("STRING_NAME", {}) == {}
        assert item.get("RELATIVE_PATH", {}) == {}
        assert item["WORKING_DIR"] == "test-application.exe"
        assert item.get("COMMAND_LINE_ARGUMENTS", {}) == {}
        assert item.get("ICON_LOCATION", {}) == {}

    def test_has_command_line_arguments_u16(self, test_data_u16):
        link_flags = c_lnk.LinkFlags(
            io.BytesIO(bytearray(b"\x20\00\00\00"))
        )  # Only has COMMAND_LINE_ARGUMENTS set to 1
        item = parse_string_data(fh=test_data_u16, link_flags=link_flags)

        assert item.get("STRING_NAME", {}) == {}
        assert item.get("RELATIVE_PATH", {}) == {}
        assert item.get("WORKING_DIR", {}) == {}
        assert item["COMMAND_LINE_ARGUMENTS"] == "test-application.exe"
        assert item.get("ICON_LOCATION", {}) == {}

    def test_has_command_line_arguments_ascii(self, test_data):
        link_flags = c_lnk.LinkFlags(
            io.BytesIO(bytearray(b"\x20\x00\x00\x00"))
        )  # only has COMMAND_LINE_ARGUMENTS set to 1)
        item = parse_string_data(fh=test_data, link_flags=link_flags)

        assert item.get("STRING_NAME", {}) == {}
        assert item.get("RELATIVE_PATH", {}) == {}
        assert item.get("WORKING_DIR", {}) == {}
        assert item["COMMAND_LINE_ARGUMENTS"] == "test-application.exe"
        assert item.get("ICON_LOCATION", {}) == {}

    def test_has_icon_location_u16(self, test_data_u16):
        link_flags = c_lnk.LinkFlags(
            io.BytesIO(bytearray(b"\x40\00\00\00"))
        )  # Only has ICON_LOCATION set to 1
        item = parse_string_data(fh=test_data_u16, link_flags=link_flags)

        assert item.get("STRING_NAME", {}) == {}
        assert item.get("RELATIVE_PATH", {}) == {}
        assert item.get("WORKING_DIR", {}) == {}
        assert item.get("COMMAND_LINE_ARGUMENTS", {}) == {}
        assert item["ICON_LOCATION"] == "test-application.exe"

    def test_has_icon_location_ascii(self, test_data):
        link_flags = c_lnk.LinkFlags(
            io.BytesIO(bytearray(b"\x40\x00\x00\x00"))
        )  # only has ICON_LOCATION set to 1)
        item = parse_string_data(fh=test_data, link_flags=link_flags)

        assert item.get("STRING_NAME", {}) == {}
        assert item.get("RELATIVE_PATH", {}) == {}
        assert item.get("WORKING_DIR", {}) == {}
        assert item.get("COMMAND_LINE_ARGUMENTS", {}) == {}
        assert item["ICON_LOCATION"] == "test-application.exe"
