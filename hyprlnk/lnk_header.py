from hyprlnk.c_lnk import c_lnk
from hyprlnk.utils.conv_epoch import convert_filetime_to_datetime
from hyprlnk.utils.parse_uuid import parse_uuid_from_bytes


def parse_lnk_header(fh, c_lnk) -> c_lnk.ShellLinkHeader:
    lnk_header = c_lnk.ShellLinkHeader(fh)

    lnk_header.LinkCLSIDParsed = parse_uuid_from_bytes(bytes(lnk_header.LinkCLSID))

    """
    For some reason the actual content length of the header is not a nice multiple of 2
    so we must skip over the remaining null bytes until we get to the end of the header.
    """
    print(f"Current offset: {hex(fh.tell())}")
    print(f"Header length: {lnk_header.HeaderSize} | Forwarding fh ->")
    fh.seek(lnk_header.HeaderSize)
    print(f"New offset: {hex(fh.tell())}\n")

    # Print LNK header info
    print("LNK Header:")
    print(f"\tLNK Header Size: {lnk_header.HeaderSize}")
    print(f"\tLNK Link CLSID: {lnk_header.LinkCLSIDParsed!s}")
    print(f"\tLNK Link Flags: {lnk_header.LinkFlags}")
    print(f"\tLNK File Attrib: {lnk_header.FileAttributes}")
    print(
        f"\tLNK Creation Time: {convert_filetime_to_datetime(lnk_header.CreationTime)}"
    )
    print(f"\tLNK Access Time: {convert_filetime_to_datetime(lnk_header.AccessTime)}")
    print(f"\tLNK Write Time: {convert_filetime_to_datetime(lnk_header.WriteTime)}\n")

    return lnk_header
