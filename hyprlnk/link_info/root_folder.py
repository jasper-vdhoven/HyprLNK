import io
import uuid

from hyprlnk.c_lnk import c_lnk


class RootFolderShellItem:
    def __init__(self, class_type_indicator, guid, sort_class, item_id_size):
        self.ClassTypeIndicator: int = class_type_indicator
        self.Guid: uuid.UUID = guid
        self.SortClass: str = sort_class.name
        self.SortClassInt: int = sort_class.value
        self.ItemIDSize: int = item_id_size


def parse_root_folder_shell_item(
    buf: io.BytesIO, class_type_indicator: int, item_id_size: int
) -> RootFolderShellItem:
    item = c_lnk.RootFolderShellItem(buf)
    item.ParsedGUID = uuid.UUID(int=item.GUID)
    print(f"\t\tSort class: {item.SortClass.name} | {hex(item.SortClass.value)}")
    print(f"\t\tGUID: {item.ParsedGUID}")

    result = RootFolderShellItem(
        class_type_indicator=class_type_indicator,
        guid=item.ParsedGUID,
        sort_class=item.SortClass,
        item_id_size=item_id_size,
    )
    return result
