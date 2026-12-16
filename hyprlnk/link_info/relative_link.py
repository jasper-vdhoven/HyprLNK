from dissect.cstruct import u32

from hyprlnk.c_lnk import c_lnk
from hyprlnk.utils.strings import parse_nbt_string


def parse_relative_link(fh, c_lnk) -> c_lnk.CommonNetworkRelativeLink:
    rel_link_start = fh.tell()
    relative_link = c_lnk.CommonNetworkRelativeLink(fh)

    print(f"\n@{hex(fh.tell())} Relative Link:")
    print(f"\tSize: {relative_link.CommonNetworkRelativeLinkSize}")
    print(f"\tFlags: {relative_link.CommonNetworkRelativeLinkFlags}")
    print(f"\tNet Name Offset: {relative_link.NetNameOffset}")
    print(f"\tDevice Name Offset: {relative_link.DeviceNameOffset}")
    print(f"\tNetwork Provider Type: {relative_link.NetworkProviderType}")

    # Check whether NetNameOffset > 0x14
    if relative_link.NetNameOffset > 0x14:
        relative_link.NetNameOffsetUnicode = u32(fh.read(4), endian="little")
        print("! Parse NetNameOffset > 0x14")
    else:
        fh.seek(rel_link_start + relative_link.NetNameOffset)
        relative_link.NetName = parse_nbt_string(fh)
        print(f"\tNetName: {relative_link.NetName}")

    # Check whether DeviceNameOffset > 0x14
    if relative_link.DeviceNameOffset > 0x14:
        relative_link.DeviceNameOffsetUnicode = u32(fh.read(4), endian="little")
        print(
            f"\tDeviceNameOffsetUnicode present with value: {relative_link.DeviceNameOffsetUnicode}"
        )

    if relative_link.CommonNetworkRelativeLinkFlags.ValidDevice == 1:
        relative_link.DeviceName = parse_nbt_string(fh)
        print(f"\tDeviceName: {relative_link.DeviceName}")
    if (
        relative_link.CommonNetworkRelativeLinkFlags.ValidDevice == 1
        and relative_link.NetNameOffset > 0x14
    ):
        # TODO: implement Unicode DeviceName parsing
        relative_link.DeviceNameUnicode = ""

    return relative_link
