import io

from dissect.cstruct import u8

from hyprlnk.link_info.file_entry import FileEntryShellItem, parse_file_entry_shell_item
from hyprlnk.link_info.root_folder import (
    RootFolderShellItem,
    parse_root_folder_shell_item,
)
from hyprlnk.link_info.shell_application import parse_application_shell_item
from hyprlnk.link_info.volume import VolumeShellItem, parse_volume_shell_item


# TODO: Expand class coverage
def parse_link_item(link_item, c_lnk):
    pseudo_fh = io.BytesIO(bytearray(link_item.Data))

    class_type_indicator = u8(pseudo_fh.read(1), endian="little")
    _ = f"Class type indicator: {hex(class_type_indicator)}"

    if class_type_indicator == 0x1F:
        print(f"\t{_} Root folder shell item")
        result: RootFolderShellItem = parse_root_folder_shell_item(
            buf=pseudo_fh,
            class_type_indicator=class_type_indicator,
            item_id_size=link_item.ItemIDSize,
        )

    elif 0x20 <= class_type_indicator <= 0x2F:
        print(f"\t{_} Volume shell item")
        result: VolumeShellItem = parse_volume_shell_item(
            buf=pseudo_fh,
            class_type_indicator=class_type_indicator,
            item_id_size=link_item.ItemIDSize,
        )

    elif 0x30 <= class_type_indicator <= 0x3F:
        print(f"\t{_} File entry shell item")
        result: FileEntryShellItem = parse_file_entry_shell_item(
            buf=pseudo_fh,
            class_type_indicator=class_type_indicator,
            item_id_size=link_item.ItemIDSize,
        )

    elif 0x40 <= class_type_indicator <= 0x4F:
        print(f"\t{_} Network location shell item")
        result = None

    elif class_type_indicator == 0x61:
        print(f"\t{_} URL shell item")
        result = None

    elif class_type_indicator == 0x71:
        print(f"\t{_} Control panel shell item")
        result = None

    else:
        result = None
        print(f"\t{_} Unknown class type - maybe Shell Application")
        pseudo_fh.seek(
            pseudo_fh.tell() - 1
        )  # Revert back one byte as we don't have a valid type indicator
        data = pseudo_fh.read(8)
        pseudo_fh.seek(pseudo_fh.tell() - 8)  # Revert back
        if b"APPS" in data[4:]:
            print("\t\tIs indeed Shell Application")
            result = parse_application_shell_item(
                buf=pseudo_fh, item_id_size=link_item.ItemIDSize
            )

    return result
