from hyprlnk.c_lnk import c_lnk
from hyprlnk.misc.id_list import parse_idlist


def parse_vista_and_above(fh, c_lnk) -> c_lnk.VistaAndAboveIDListDataBlock:
    # TODO: Add unit test
    vista_and_above_idlist = c_lnk.VistaAndAboveIDListDataBlock(fh)

    # TODO: actually parse IDList here
    vista_and_above_idlist.IDList = parse_idlist(
        fh=fh, c_lnk=c_lnk, block_size=vista_and_above_idlist.BlockSize
    )

    return vista_and_above_idlist
