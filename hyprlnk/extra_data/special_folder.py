from hyprlnk.c_lnk import c_lnk


def parse_special_folder(fh, c_lnk) -> c_lnk.SpecialFolderDataBlock:
    # TODO: Add unit test
    special_folder = c_lnk.SpecialFolderDataBlock(fh)

    print(f"\t\tFolder ID: {special_folder.SpecialFolderID}")
    print(f"\t\tOffset: {special_folder.Offset}")
    return special_folder
