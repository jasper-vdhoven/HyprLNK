import uuid

from hyprlnk.c_lnk import c_lnk


def parse_known_folder(fh, c_lnk) -> c_lnk.KnownFolderDataBlock:
    # TODO: Add unit test
    known_folder = c_lnk.KnownFolderDataBlock(fh)

    print(f"\t\tKnown folder ID: {uuid.UUID(int=known_folder.KnownFolderID)!s}")
    print(f"\t\tKnown Offset: {known_folder.Offset}")
    return known_folder
