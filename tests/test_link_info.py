import io

from hyprlnk.c_lnk import c_lnk
from hyprlnk.link_info.relative_link import parse_relative_link


class TestLinkInfo:
    def test_common_network_relative_link(self):
        """
        Test parsing of CommonNetworkRelativeLink data with:
        - Valid NetType set
        - NetNameOffset <= 14
        - NetName set
        - NetworkProviderType set
        - DeviceNameOffset <= 14
        :return: None
        """

        # Test data
        test_data = io.BytesIO(
            bytearray(
                b"\x52\x00\x00\x00\x02\x00\x00\x00\x14\x00\x00\x00\x00\x00\x00\x00\x00\x00\x2e\x00\x5c\x5c\x49\x52\x41\x2d\x44\x4f\x43\x55\x4d\x45\x4e\x54\x53\x2d\x46\x49\x58\x2d\x53\x55\x52\x56\x49\x56\x4f\x52\x2e\x54\x52\x59\x43\x4c\x4f\x55\x44\x46\x4c\x41\x52\x45\x2e\x43\x4f\x4d\x40\x53\x53\x4c\x5c\x44\x41\x56\x57\x57\x57\x52\x4f\x4f\x54\x00"
            )
        )
        item = parse_relative_link(fh=test_data, c_lnk=c_lnk)

        assert item.CommonNetworkRelativeLinkSize == 82
        assert item.CommonNetworkRelativeLinkFlags.ValidDevice == 0
        assert item.CommonNetworkRelativeLinkFlags.ValidNetType == 1
        assert item.DeviceNameOffset == 0
        assert (
            item.NetName
            == "\\\\IRA-DOCUMENTS-FIX-SURVIVOR.TRYCLOUDFLARE.COM@SSL\\DAVWWWROOT\x00"
        )
        assert item.NetNameOffset == 20
        assert item.NetworkProviderType.name == "WNNC_NET_DAV"
