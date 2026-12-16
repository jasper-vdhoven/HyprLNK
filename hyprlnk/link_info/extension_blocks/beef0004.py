import io
from datetime import datetime

from dissect.cstruct import u16, u32, u64

from hyprlnk.c_lnk import c_lnk
from hyprlnk.utils.conv_epoch import fat_timestamp_to_datetime
from hyprlnk.utils.strings import parse_char16_string_with_nbt


class Beef0004Block:
    def __init__(
        self,
        creation,
        access,
        long_name_offset,
        first_ext_block_offset,
        unknown1=None,
        file_ref=None,
        unknown2=None,
        localised_name_offset=None,
        unknown_3=None,
        unknown_4=None,
        long_name=None,
    ):
        self.CreationTime: datetime = creation
        self.LastAccessTime: datetime = access
        self.LongNameOffset: int = long_name_offset
        self.FirstExtensionBlockOffset: int = first_ext_block_offset
        self.Unknown1 = unknown1
        self.FileReference = file_ref
        self.Unknown2 = unknown2
        self.LocalisedNameOffset = localised_name_offset
        self.Unknown3 = unknown_3
        self.Unknown4 = unknown_4
        self.LongName = long_name


def parse_beef0004_block(buf: io.BytesIO, ext_version: int):
    unknown_1 = None
    unknown_2 = None
    unknown_3 = None
    unknown_4 = None
    long_name = None
    file_reference = None
    localised_name_offset = None
    first_ext_block_offset = None

    print("\n\t\tParsing 0xBeef0004 block")
    creation_timestamp = u32(buf.read(4), endian="little")
    converted_creation = fat_timestamp_to_datetime(fat_timestamp=creation_timestamp)
    last_access_timestamp = u32(buf.read(4), endian="little")
    converted_last_access = fat_timestamp_to_datetime(
        fat_timestamp=last_access_timestamp
    )
    print(f"\t\t\tCreation timestamp: {converted_creation}")
    print(f"\t\t\tLast access timestamp: {converted_last_access}")

    long_name_offset = u16(buf.read(2), endian="little")
    print(f"\t\t\tLong name offset: {long_name_offset}")

    if ext_version >= 7:
        unknown_1 = u16(buf.read(2), endian="little")
        print(f"\t\t\tUnknown 1 value: {unknown_1}")
        file_reference = c_lnk.NTFSFileReference(buf)
        print(f"\t\t\tMFT entry index: {file_reference.MFTEntryIndex}")
        print(f"\t\t\tSequence number: {file_reference.SequenceNumber}")

        unknown_2 = u64(buf.read(8), endian="little")
        print(f"\t\t\tUnknown 2 value: {unknown_2}")

    if ext_version >= 3:
        localised_name_offset = u16(buf.read(2), endian="little")
        print(f"\t\t\tLocalised name offset: {localised_name_offset}")

    if ext_version >= 9:
        unknown_3 = u32(buf.read(4), endian="little")
        print(f"\t\t\tUnknown 3 value: {unknown_3}")

    if ext_version >= 8:
        unknown_4 = u32(buf.read(4), endian="little")
        print(f"\t\t\tUnknown 4 value: {unknown_4}")

    if ext_version >= 3:
        long_name = parse_char16_string_with_nbt(buf=buf)
        clean_long_name = long_name.strip("\x00")
        print(f"\t\t\tLong name: {clean_long_name}")

    # TODO: If extension version >= 3 and long string size > 0

    # TODO: If extension version >= 7 and long string size > 0

    if ext_version >= 2:
        first_ext_block_offset = u16(buf.read(2), endian="little")
        print(f"\t\t\tFirst extension block offset: {first_ext_block_offset}")

    return Beef0004Block(
        creation=converted_creation,
        access=converted_last_access,
        long_name_offset=long_name_offset,
        first_ext_block_offset=first_ext_block_offset,
        long_name=long_name,
        unknown1=unknown_1,
        unknown2=unknown_2,
        unknown_3=unknown_3,
        unknown_4=unknown_4,
        file_ref=file_reference,
        localised_name_offset=localised_name_offset,
    )
