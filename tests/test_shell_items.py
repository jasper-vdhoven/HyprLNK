import io

from hyprlnk.link_info.file_entry import parse_file_entry_shell_item


class TestShellItems:
    def test_shell_file_entry_item(self):
        """
        Test parsing of Shell Item FileEntryShellItem
        :return:
        """

        test_data = io.BytesIO(
            bytearray(
                b"\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x57\x69\x6e\x64\x6f\x77\x73\x5c\x53\x79\x53\x74\x65\x6d\x33\x32\x5c\x43\x4d\x64\x2e\x65\x78\x65\x00"
            )
        )
        item = parse_file_entry_shell_item(
            buf=test_data, class_type_indicator=50, item_id_size=39
        )

        assert item.Unknown1 == 0
        assert item.FileSize == 0
        assert item.FileAttributeFlags == 0
        assert item.PrimaryName == "Windows\\SyStem32\\CMd.exe"
        assert item.ExtensionBlock is None
        assert item.LastModificationDate == 0
