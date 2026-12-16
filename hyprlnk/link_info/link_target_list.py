from dissect.cstruct import u16

from hyprlnk.c_lnk import c_lnk
from hyprlnk.link_info.link_item import parse_link_item
from hyprlnk.misc.id_list import IDList
from hyprlnk.misc.uplnk_classes import AnalysisMessage


def parse_link_target_list(fh, c_lnk, file_size: int) -> c_lnk.LinkTargetIDList | list:
    messages = []
    errors = []

    print("Link Target ID List bit set; parsing Link Target ID List...")
    """
    As Link items are dynamic in size, we cannot parse them directly through structs.
    Instead we parse the entire data section, and the process the data itself until
    the end of the byte buffer.
    """

    # TODO: parse the LinkTargetIDList data with Dissect.cstruct and parse data bytes afterwards
    try:
        link_target_list = c_lnk.LinkTargetIDList(fh)
        if link_target_list.IDListSize > file_size:
            messages.append(
                AnalysisMessage(
                    level="WARN",
                    message=f"LinkTargetIDList has a declared length exceeding total file size. Declared size: {link_target_list.IDListSize} | File size: {file_size}",
                )
            )
            # TODO: add this as a heuristic
            print(
                f"\t!!! LinkTargetIDList has a declared length exceeding total file size. Declared size: {link_target_list.IDListSize} | File size: {file_size}"
            )
            print(
                "\tWill attempt to parse present data as valid LinkTargetIDList. Expect EOF error somewhere in ItemID list ..."
            )
    except EOFError as e:
        print(f"EOF Error: {e}")

    print(f"Link TargetID List Size: {link_target_list.IDListSize}")

    # TODO: refactor to use _parse_idlist() instead
    offset = 0
    link_elements = []
    try:
        while offset < link_target_list.IDListSize - 2:
            offset_pre_parse = fh.tell()
            element = c_lnk.ItemID(fh)

            result = parse_link_item(link_item=element, c_lnk=c_lnk)

            link_elements.append(result)
            offset += element.ItemIDSize
    except EOFError as e:
        errors.append(
            AnalysisMessage(
                level="ERROR",
                message="Encountered EOFError whilst parsing LinkTargetIDList data with error: {e}",
            )
        )
        print(
            f"\tEncountered EOFError whilst parsing LinkTargetIDList data with error: {e}"
        )
        print(
            f"\tReverting file handle to previous offset at: {hex(offset_pre_parse)}..."
        )
        fh.seek(offset_pre_parse)

    terminal_id = u16(fh.read(2), endian="little")

    link_target_list.IDList = IDList(item_list=link_elements, terminal_id=terminal_id)

    return link_target_list, messages, errors
