import io

from hyprlnk.c_lnk import c_lnk
from hyprlnk.link_info.extension_blocks.beef0004 import parse_beef0004_block


class ExtensionBlock:
    def __init__(self, size, version, signature, data):
        self.ExtensionSize: int = size
        self.ExtensionVersion: int = version
        self.ExtensionSignature: int = signature
        self.Data = data


def parse_extension_block(buf: io.BytesIO):
    extension_block = c_lnk.ExtensionBlock(buf)
    print(f"\t\tExtension size: {extension_block.ExtensionSize}")
    print(
        f"\t\tExtension version {extension_block.ExtensionVersion.name} | {hex(extension_block.ExtensionVersion.value)}"
    )
    print(f"\t\tExtension signature: {hex(extension_block.ExtensionSignature)}")

    match extension_block.ExtensionSignature:
        case 0xBEEF0004:
            data_block = parse_beef0004_block(
                buf=buf, ext_version=extension_block.ExtensionVersion.value
            )
        case _:
            print("!! Implement !!")

    return ExtensionBlock(
        size=extension_block.ExtensionSize,
        version=extension_block.ExtensionVersion,
        signature=extension_block.ExtensionSignature,
        data=data_block,
    )
