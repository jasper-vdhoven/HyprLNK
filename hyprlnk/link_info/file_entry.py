import io
from datetime import datetime
from enum import Enum

from hyprlnk.c_lnk import c_lnk
from hyprlnk.link_info.extension_blocks.extension_block import (
    ExtensionBlock,
    parse_extension_block,
)
from hyprlnk.utils.file import get_remaining_bytes
from hyprlnk.utils.strings import parse_nbt_string


class FileEntryShellItem:
    def __init__(
        self,
        class_type_indicator,
        unknown1,
        size,
        modified,
        flags,
        ext_block,
        item_id_size,
        primary_name,
    ):
        self.ClassTypeIndicator: int = class_type_indicator
        self.Unknown1: int = unknown1
        self.FileSize: int = size
        self.LastModificationDate: datetime = modified
        self.FileAttributeFlags: c_lnk.FileAttributeFlags = flags
        self.ExtensionBlock: ExtensionBlock = ext_block
        self.ItemIDSize: int = item_id_size
        self.PrimaryName: str = primary_name


class FileEntryShellTypes(Enum):
    """
    Enum defs taken from
    https://github.com/libyal/libfwsi/blob/main/documentation/Windows%20Shell%20Item%20format.asciidoc#34-file-entry-shell-item
    """

    Directory = 0x1
    File = 0x2
    UnicodeStrings = 0x44
    Unknown = 0x8
    ClassIdentifier = 0x80


def parse_file_entry_shell_item(
    buf: io.BytesIO, class_type_indicator: int, item_id_size: int
) -> FileEntryShellItem:
    bit_remainder: int = class_type_indicator & ~0x70 & 0xFF
    type_indicator = FileEntryShellTypes(bit_remainder)
    print(f"\t\tFile entry type: {type_indicator.name}")

    file_entry_shell_item = c_lnk.FileEntryShellItem(buf)
    primary_name = parse_nbt_string(buf).strip("\x00")
    print(f"\t\tFile size: {file_entry_shell_item.FileSize}")
    print(f"\t\tLast modified date: {file_entry_shell_item.LastModificationDate}")
    print(f"\t\tFile attribute flags: {file_entry_shell_item.FileAttributeFlags}")
    print(f"\t\tPrimary Name: {primary_name}")

    remaining_bytes = get_remaining_bytes(fh=buf)
    extension_block = None
    # As there is no clear indicator *when* this should be present, simply check whether we have remaining bytes at all
    if remaining_bytes > 0:
        extension_block = parse_extension_block(buf=buf)

    return FileEntryShellItem(
        class_type_indicator=class_type_indicator,
        unknown1=file_entry_shell_item.Unknown1,
        size=file_entry_shell_item.FileSize,
        modified=file_entry_shell_item.LastModificationDate,
        flags=file_entry_shell_item.FileAttributeFlags,
        ext_block=extension_block,
        item_id_size=item_id_size,
        primary_name=primary_name,
    )
