from dissect.cstruct import u8

from hyprlnk.c_lnk import c_lnk
from hyprlnk.link_info.relative_link import parse_relative_link
from hyprlnk.utils.strings import parse_nbt_string


def parse_link_info(fh, c_lnk) -> c_lnk.LinkInfo:
    link_info = c_lnk.LinkInfo(fh)
    # TODO: implement proper checks for VolumeLabelOffset & VolumeLabelOffsetUnicode
    """
    VolumeLabelOffset (4 bytes): A 32-bit, unsigned integer that specifies the location of a string that
    contains the volume label of the drive that the link target is stored on. This value is an offset, in
    bytes, from the start of the VolumeID structure to a NULL-terminated string of characters, defined
    by the system default code page. The volume label string is located in the Data field of this
    structure.

    If the value of this field is 0x00000014, it MUST be ignored, and the value of the
    VolumeLabelOffsetUnicode field MUST be used to locate the volume label string.

    VolumeLabelOffsetUnicode (4 bytes): An optional, 32-bit, unsigned integer that specifies the
    location of a string that contains the volume label of the drive that the link target is stored on.
    This value is an offset, in bytes, from the start of the VolumeID structure to a NULL-terminated
    string of Unicode characters. The volume label string is located in the Data field of this structure.

    If the value of the VolumeLabelOffset field is not 0x00000014, this field MUST NOT be present;
    instead, the value of the VolumeLabelOffset field MUST be used to locate the volume label
    string.
    """

    # Link Info
    print(f"@{hex(fh.tell())} Link Info:")
    print(f"\tSize: {link_info.LinkInfoSize}")
    print(f"\tHeader Size: {link_info.LinkInfoHeaderSize}")
    print(f"\tFlags: {link_info.LinkInfoFlags}")
    print(f"\tLocal Base Path Offset: {link_info.LocalBasePathOffset}")
    print(
        f"\tCommon Network Relative Link Offset: {link_info.CommonNetworkRelativeLinkOffset}"
    )
    print(f"\tCommon Path Suffix Offset: {link_info.CommonPathSuffixOffset}")

    link_info_start = fh.tell() - 28

    """
    As LNKs can be loosely defined, we may have a LinkInfo size of 0.
    If there is no valid LinkInfo, we also need not continue to parse it.
    """
    if link_info.LinkInfoSize == 0:
        return link_info

    fh.seek(link_info_start + link_info.CommonPathSuffixOffset)
    common_path_suffix = parse_nbt_string(fh)
    print(f"\tCommon Path Suffix: {common_path_suffix}")
    link_info.CommonPathSuffix = common_path_suffix

    if link_info.LinkInfoFlags.VolumeIDAndLocalBasePath == 1:
        print("VolumeIDAndLocalBasePath flag set; parsing variable data...")
        print(f"@{hex(fh.tell())} VolumeID")
        fh.seek(
            link_info_start + link_info.VolumeIDOffset
        )  # revert to beginning of LinkInfo
        link_info.VolumeID = c_lnk.VolumeID(fh)
        print(f"\tSize: {link_info.VolumeID.VolumeIDSize}")
        print(f"\tDrive Type: {link_info.VolumeID.DriveType.name}")
        print(f"\tDrive Serial Number: {link_info.VolumeID.DriveSerialNumber}")
        print(f"\tVolume Label Offset: {link_info.VolumeID.VolumeLabelOffset}")

        print("Parsing LocalBasePath ...")
        fh.seek(link_info_start + link_info.LocalBasePathOffset)
        local_base_path = ""
        while True:
            data = u8(fh.read(1), endian="little")
            if data == 0:
                _ = chr(u8(fh.read(1), endian="little"))
                break
            local_base_path += chr(data)
        print(f"\tParsed buffer: {local_base_path}")

        link_info.LocalBasePath = local_base_path

    if link_info.LinkInfoFlags.CommonNetworkRelativeLinkAndPathSuffix == 1:
        fh.seek(link_info_start + link_info.CommonNetworkRelativeLinkOffset)
        link_info.CommonNetworkRelativeLink = parse_relative_link(fh=fh, c_lnk=c_lnk)

    return link_info
