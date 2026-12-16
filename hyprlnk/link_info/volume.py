import io


class VolumeShellItem:
    def __init__(self, class_type_indicator, volume_name, item_id_size):
        self.ClassTypeIndicator: int = class_type_indicator
        self.VolumeName = volume_name
        self.ItemIDSize: int = item_id_size


def parse_volume_shell_item(
    buf: io.BytesIO, class_type_indicator: int, item_id_size: int
) -> VolumeShellItem:
    string_data = (
        buf.read(item_id_size - 3).decode("ascii", errors="replace").strip("\x00")
    )
    print(f"\t\tVolume Name: '{string_data}'")
    if item_id_size > 25:
        print("ItemIDSize > 25 | PARSE THIS!!!!")

    return VolumeShellItem(
        class_type_indicator=class_type_indicator,
        volume_name=string_data,
        item_id_size=item_id_size,
    )
