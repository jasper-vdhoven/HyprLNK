import io
import logging
from types import NoneType

from hyprlnk.c_lnk import c_lnk
from hyprlnk.extra_data.property_store import (
    parse_serialised_data_block,
)


class ApplicationShellItem:
    def __init__(
        self, unknown_1, item_size, unknown_3, unknown_4, signature, prop_store
    ):
        self.Unknown1 = unknown_1
        self.ItemSize = item_size
        self.Signature: str = signature
        self.Unknown3 = unknown_3
        self.Unknown4 = unknown_4
        self.PropertyStoreItems: list = prop_store


def parse_application_shell_item(buf: io.BytesIO, item_id_size: int):
    app_item = c_lnk.ApplicationShellItem(buf)
    items = []
    progress = 0
    if app_item.ItemSize > 0:
        while progress < item_id_size:
            try:
                item, item_size = parse_serialised_data_block(
                    buf=buf, logger=logging.getLogger("uplnk")
                )
                if not isinstance(item, NoneType):
                    items.append(item)
                progress += item_size
                if item_size == 0:
                    break
            except EOFError as e:
                print(f"\t\tEOF when parsing Application Shell item: {e}")
                break
    return ApplicationShellItem(
        unknown_1=app_item.Unknown1,
        item_size=app_item.ItemSize,
        unknown_3=app_item.Unknown3,
        unknown_4=app_item.Unknown4,
        signature=app_item.Signature,
        prop_store=items,
    )
