import io
from uuid import UUID

from hyprlnk.c_lnk import c_lnk
from hyprlnk.hyprlnk import (
    parse_link_info,
    parse_link_target_list,
    parse_lnk_header,
    parse_nbt_string,
    parse_tracker_block,
)
from hyprlnk.link_info.extension_blocks.extension_block import ExtensionBlock
from hyprlnk.link_info.file_entry import FileEntryShellItem
from hyprlnk.link_info.root_folder import RootFolderShellItem
from hyprlnk.link_info.volume import VolumeShellItem
from hyprlnk.misc.id_list import parse_idlist
from tests._utils import absolute_path


class TestLNKClass:
    def test_parse_valid_lnk_header(self):
        target_data = absolute_path("_data/pestudio.lnk")
        with open(target_data, "rb") as fh:
            lnk_header = parse_lnk_header(fh=fh, c_lnk=c_lnk)

            assert len(lnk_header) > 0

            assert lnk_header.HeaderSize == 76
            assert lnk_header.LinkCLSID == [
                1,
                20,
                2,
                0,
                0,
                0,
                0,
                0,
                192,
                0,
                0,
                0,
                0,
                0,
                0,
                70,
            ]

            """
            Test and assert LNK header LinkFlags bitfields
            """

            link_flags_assert_zero = [
                "HasName",
                "HasArguments",
                "HasIconLocation",
                "ForceNoLinkInfo",
                "HasExpString",
                "RunInSeparateProcess",
                "Unused1",
                "HasDarwinID",
                "RunAsUser",
                "HasExpIcon",
                "NoPidAlias",
                "Unused2",
                "RunWithShimLayer",
                "ForceNoLinkTrack",
                "DisableLinkPathTracking",
                "DisableKnownFolderAlias",
                "AllowLinkToLink",
                "UnaliasOnSave",
                "PreferEnvironmentPath",
                "KeepLocalIDListForUNCTarget",
                "padding",
                "DisableKnownFolderTracking",
            ]

            link_flags_assert_one = [
                "EnableTargetMetadata",
                "HasLinkTargetIDList",
                "HasLinkInfo",
                "HasRelativePath",
                "HasWorkingDir",
                "IsUnicode",
            ]

            for attr in link_flags_assert_zero:
                assert getattr(lnk_header.LinkFlags, attr) == 0

            for attr in link_flags_assert_one:
                assert getattr(lnk_header.LinkFlags, attr) == 1

            """
            Test and assert LNK header FileAttribute bitfields
            """
            assert lnk_header.FileAttributes.FILE_ATTRIBUTE_ARCHIVE == 1

            file_attr_assert_zero = [
                "FILE_ATTRIBUTE_COMPRESSED",
                "FILE_ATTRIBUTE_DIRECTORY",
                "FILE_ATTRIBUTE_COMPRESSED",
                "FILE_ATTRIBUTE_DIRECTORY",
                "FILE_ATTRIBUTE_ENCRYPTED",
                "FILE_ATTRIBUTE_HIDDEN",
                "FILE_ATTRIBUTE_NORMAL",
                "FILE_ATTRIBUTE_NOT_CONTENT_INDEXED",
                "FILE_ATTRIBUTE_OFFLINE",
                "FILE_ATTRIBUTE_READONLY",
                "FILE_ATTRIBUTE_REPARSE_POINT",
                "FILE_ATTRIBUTE_SPARSE_FILE",
                "FILE_ATTRIBUTE_SYSTEM",
                "FILE_ATTRIBUTE_TEMPORARY",
            ]

            for attr in file_attr_assert_zero:
                assert getattr(lnk_header.FileAttributes, attr) == 0

            assert lnk_header.CreationTime == 132788715804069215
            assert lnk_header.AccessTime == 132788716150331241
            assert lnk_header.WriteTime == 132782378820000000
            assert lnk_header.FileSize == 611840
            assert lnk_header.IconIndex == 0
            assert lnk_header.ShowCommand == 1

            assert lnk_header.HotKey.HotKeys == 0
            hk_assert_zero = [
                "HOTKEYF_ALT",
                "HOTKEYF_CONTROL",
                "HOTKEYF_SHIFT",
            ]
            for attr in hk_assert_zero:
                assert getattr(lnk_header.HotKey.ModifierKeys, attr) == 0

    def test_parse_link_target_list(self):
        target_data = absolute_path("_data/pestudio.lnk")
        with open(target_data, "rb") as fh:
            fh.seek(76)  # Offset of where LinkTargetListID starts
            link_target_list, _messages, _errors = parse_link_target_list(
                fh=fh, c_lnk=c_lnk, file_size=1381
            )

            assert len(link_target_list) > 0

            assert link_target_list.IDListSize == 379

            # assert each of the five (5) ItemIDs are parsed properly
            id_1 = link_target_list.IDList.ItemIDList[0]
            id_2 = link_target_list.IDList.ItemIDList[1]
            id_3 = link_target_list.IDList.ItemIDList[2]
            id_4 = link_target_list.IDList.ItemIDList[3]
            id_5 = link_target_list.IDList.ItemIDList[4]

            assert isinstance(id_1, RootFolderShellItem)
            assert id_1.ItemIDSize == 20
            assert id_1.ClassTypeIndicator == 31
            assert id_1.Guid == UUID("9d30302b-0008-d8a2-1069-3aea20d04fe0")
            assert id_1.SortClass == "MY_COMPUTER"
            assert id_1.SortClassInt == 80

            assert isinstance(id_2, VolumeShellItem)
            assert id_2.ItemIDSize == 25
            assert id_2.VolumeName == "C:\\"
            assert id_2.ClassTypeIndicator == 47

            assert isinstance(id_3, FileEntryShellItem)
            assert id_3.ClassTypeIndicator == 49
            assert isinstance(id_3.ExtensionBlock, ExtensionBlock)
            assert id_3.FileAttributeFlags.value == 0x11
            assert id_3.FileAttributeFlags.name == "FILE_ATTRIBUTE_DIRECTORY_READONLY"
            assert id_3.FileSize == 0
            assert id_3.ItemIDSize == 140
            assert id_3.LastModificationDate == 2052739920
            assert id_3.Unknown1 == 0

            assert isinstance(id_4, FileEntryShellItem)
            assert id_4.ClassTypeIndicator == 49
            assert isinstance(id_4.ExtensionBlock, ExtensionBlock)
            assert id_4.FileAttributeFlags.value == 0x10
            assert id_4.FileAttributeFlags.name == "FILE_ATTRIBUTE_DIRECTORY"
            assert id_4.FileSize == 0
            assert id_4.ItemIDSize == 90
            assert id_4.LastModificationDate == 2068534096
            assert id_4.Unknown1 == 0

            assert isinstance(id_5, FileEntryShellItem)
            assert id_5.ClassTypeIndicator == 50
            assert isinstance(id_5.ExtensionBlock, ExtensionBlock)
            assert id_5.FileAttributeFlags.value == 0x20
            assert id_5.FileAttributeFlags.name == "FILE_ATTRIBUTE_ARCHIVE"
            assert id_5.FileSize == 611840
            assert id_5.ItemIDSize == 102
            assert id_5.LastModificationDate == 991253321
            assert id_5.Unknown1 == 0

    def test_parse_link_info(self):
        target_data = absolute_path("_data/pestudio.lnk")
        with open(target_data, "rb") as fh:
            fh.seek(457)

            link_info = parse_link_info(fh=fh, c_lnk=c_lnk)

            assert len(link_info) > 0

            assert link_info.LinkInfoSize == 85
            assert link_info.LinkInfoHeaderSize == 28

            lf = link_info.LinkInfoFlags
            lf_assert_zero = [
                "CommonNetworkRelativeLinkAndPathSuffix",
                "buffer",
            ]
            lf_assert_one = [
                "VolumeIDAndLocalBasePath",
            ]

            for attr in lf_assert_zero:
                assert getattr(lf, attr) == 0

            for attr in lf_assert_one:
                assert getattr(lf, attr) == 1

            assert link_info.VolumeIDOffset == 28
            assert link_info.LocalBasePathOffset == 45
            assert link_info.CommonNetworkRelativeLinkOffset == 0

            vid = link_info.VolumeID
            assert vid.VolumeIDSize == 17
            assert vid.DriveType == 3
            assert vid.DriveSerialNumber == 647567612
            assert vid.VolumeLabelOffset == 16
            assert vid.Data == b"\x00"

            assert link_info.CommonPathSuffixOffset == 84
            assert (
                link_info.LocalBasePath == "C:\\Program Files\\pestudio\\pestudio.exe"
            )

    def test_parse_tracker_block(self):
        target_data = absolute_path("_data/pestudio.lnk")
        with open(target_data, "rb") as fh:
            fh.seek(668)
            tracker_block = parse_tracker_block(fh=fh, c_lnk=c_lnk)
            assert len(tracker_block) > 0

            assert tracker_block.BlockSize == 96
            assert tracker_block.BlockSignature == 2684354563
            assert tracker_block.Length == 88
            assert tracker_block.Version == 0
            assert tracker_block.MachineID == b"desktop-i2purd1\x00"
            assert tracker_block.Droid[0] == 223845294163645424994917718199940526730
            assert tracker_block.Droid[1] == 215867448041338039248511256022864099457
            assert (
                tracker_block.DroidBirth[0] == 223845294163645424994917718199940526730
            )
            assert (
                tracker_block.DroidBirth[1] == 215867448041338039248511256022864099457
            )

    def test_parse_nbt_string(self):
        test_string = io.BytesIO(
            b"\x43\x3a\x5c\x50\x72\x6f\x67\x72\x61\x6d\x20\x46\x69\x6c\x65\x73\x5c\x70\x65\x73\x74\x75\x64\x69\x6f\x5c\x70\x65\x73\x74\x75\x64\x69\x6f\x2e\x65\x78\x65\x00"
        )
        parsed_string = parse_nbt_string(test_string)
        assert len(parsed_string) > 0
        assert len(parsed_string) == 39
        assert isinstance(parsed_string, str)
        assert parsed_string[-1] == "\x00"

    def test_parse_id_list(self):
        # TODO: Make test data a 'fixture' to test Vista and above parsing
        test_data = io.BytesIO(
            b"\x14\x00\x1f\x50\xe0\x4f\xd0\x20\xea\x3a\x69\x10\xa2\xd8\x08\x00\x2b\x30\x30\x9d\x3a\x00\x2e\x80\x05\x39\x8e\x08\x23\x03\x02\x4b\x98\x26\x5d\x99\x42\x8e\x11\x5f\x26\x00\x01\x00\x26\x00\xef\xbe\x11\x00\x00\x00\x96\xae\x33\x86\x54\x19\xdb\x01\x34\xff\x3c\xc7\xab\x5d\xdb\x01\x34\xff\x3c\xc7\xab\x5d\xdb\x01\x14\x00\x92\x00\x32\x00\x14\x40\x02\x00\x9b\x59\xfd\x7a\x20\x00\x43\x50\x5f\x69\x73\x5f\x72\x65\x71\x75\x69\x72\x65\x64\x5f\x66\x6f\x72\x5f\x4b\x50\x4e\x5f\x2e\x65\x6d\x6c\x00\x68\x00\x09\x00\x04\x00\xef\xbe\x9b\x59\xfc\x7a\x9b\x59\xfd\x7a\x2e\x00\x00\x00\x6b\x1f\x00\x00\x00\x00\x5e\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x94\xbc\xd7\x00\x43\x00\x50\x00\x5f\x00\x69\x00\x73\x00\x5f\x00\x72\x00\x65\x00\x71\x00\x75\x00\x69\x00\x72\x00\x65\x00\x64\x00\x5f\x00\x66\x00\x6f\x00\x72\x00\x5f\x00\x4b\x00\x50\x00\x4e\x00\x5f\x00\x2e\x00\x65\x00\x6d\x00\x6c\x00\x00\x00\x2a\x00\x00\x00"
        )
        id_list = parse_idlist(fh=test_data, c_lnk=c_lnk, block_size=234)
        assert len(id_list.ItemIDList) > 0
        assert id_list.TerminalID == 0

        idl_1 = id_list.ItemIDList[0]
        idl_2 = id_list.ItemIDList[1]
        idl_3 = id_list.ItemIDList[2]

        assert idl_1.ItemIDSize == 20
        assert idl_1.ClassTypeIndicator == 31
        assert idl_1.SortClassInt == 80
        assert idl_1.SortClass == "MY_COMPUTER"
        assert idl_1.Guid == UUID(
            int=208939002549924121592886336250388172768
        )  # UUID('9d30302b-0008-d8a2-1069-3aea20d04fe0')

        assert idl_2.ItemIDSize == 58
        assert idl_2.ClassTypeIndicator == 46
        assert (
            idl_2.VolumeName
            == "�\x059�\x08#\x03\x02K�&]�B�\x11_&\x00\x01\x00&\x00��\x11\x00\x00\x00��3�T\x19�\x014�<��]�\x014�<��]�\x01\x14"
        )

        assert idl_3.ItemIDSize == 146
        assert idl_3.ClassTypeIndicator == 50
        assert idl_3.Unknown1 == 0
        assert idl_3.FileSize == 147476
        assert idl_3.LastModificationDate == 2063423899
        assert idl_3.FileAttributeFlags.value == 32  # FILE_ATTRIBUTE_ARCHIVE
        assert idl_3.PrimaryName == "CP_is_required_for_KPN_.eml"
        # Extension block section
        ext_block = idl_3.ExtensionBlock
        assert ext_block.ExtensionSize == 104
        assert ext_block.ExtensionVersion.value == 9  # WINDOWS_81_10
        assert ext_block.ExtensionSignature == 3203334148
        # Ext block data section
        assert str(ext_block.Data.CreationTime) == "1601-01-01 00:03:26.335836+00:00"
        assert str(ext_block.Data.LastAccessTime) == "1601-01-01 00:03:26.342389+00:00"
        assert ext_block.Data.LongNameOffset == 46
        assert ext_block.Data.FirstExtensionBlockOffset == 42
        assert ext_block.Data.Unknown1 == 0
        assert ext_block.Data.Unknown2 == 0
        assert ext_block.Data.Unknown3 == 0
        assert ext_block.Data.Unknown4 == 14138516
        assert ext_block.Data.LongName == "CP_is_required_for_KPN_.eml\x00"
