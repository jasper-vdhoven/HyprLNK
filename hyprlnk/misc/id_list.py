from hyprlnk.c_lnk import c_lnk
from hyprlnk.link_info.link_item import parse_link_item


class IDList:
    def __init__(self, item_list: list, terminal_id):
        self.ItemIDList = item_list
        self.TerminalID = terminal_id


def parse_idlist(fh, c_lnk, block_size: int) -> c_lnk.IDList:
    progress = 0
    list_elements = []
    while progress <= block_size - 8:
        element = c_lnk.ItemID(fh)
        if element.ItemIDSize == 0:
            terminal_id = element.ItemIDSize
            break

        result = parse_link_item(link_item=element, c_lnk=c_lnk)

        print(f"\t\tItemIDSize: {element.ItemIDSize}")
        print(f"\t\tItemID Data: {element.Data}")

        list_elements.append(result)
        progress += len(element)

    return IDList(item_list=list_elements, terminal_id=terminal_id)
