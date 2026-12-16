from hyprlnk.c_lnk import c_lnk


def parse_shim_data_block(fh, c_lnk) -> c_lnk.ShimDataBlock:
    shim_data = c_lnk.ShimDataBlock(fh)
    shim_data.LayerName = fh.read(shim_data.BlockSize - 8)

    print(f"\t\tLayerName: {shim_data.LayerName.decode('utf-16', errors='replace')}")

    return shim_data
