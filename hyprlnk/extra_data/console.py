from hyprlnk.c_lnk import c_lnk


def parse_console_data(fh, c_lnk, block_header) -> c_lnk.ConsoleDataBlock | None:
    # TODO: Add unit test
    # TODO: Propagate block size mismatch to caller
    """
    Parse and process the Console Data Block within an LNK extra data section.

    :param fh:
    :param c_lnk:
    :param block_header:
    :return:
    """

    """
    BlockSize (4 bytes): A 32-bit, unsigned integer that specifies the size of the ConsoleDataBlock
    structure. This value MUST be 0x000000CC.

    Not all LNKs appears to follow this. To ensure we don't run into an EOF error, a bounds check
    must be implemented.
    """

    if block_header.BlockSize != 204:
        print(
            f"\t\tConsole Data block size != 0xCC | 204. Value: {block_header.BlockSize}"
        )
    try:
        console_props = c_lnk.ConsoleDataBlock(fh)
        console_props.FaceName = (
            bytearray(console_props.FaceName)
            .decode("utf-16", errors="replace")
            .strip("\x00")
        )

        print(f"\t\tFillAttributes: {console_props.FillAttributes}")
        print(f"\t\tPopupFillAttributes: {console_props.PopupFillAttributes}")
        print(f"\t\tScreenBufferSizeX: {console_props.ScreenBufferSizeX}")
        print(f"\t\tScreenBufferSizeY: {console_props.ScreenBufferSizeY}")
        print(f"\t\tWindowSizeX: {console_props.WindowSizeX}")
        print(f"\t\tWindowSizeY: {console_props.WindowSizeY}")
        print(f"\t\tWindowOriginX: {console_props.WindowOriginX}")
        print(f"\t\tWindowOriginY: {console_props.WindowOriginY}")
        print(f"\t\tFontSize: {console_props.FontSize}")
        print(f"\t\tFontFamily: {console_props.FontFamily}")
        print(f"\t\tFontWeight: {console_props.FontWeight}")
        print(f"\t\tFace Name: {console_props.FaceName}")
        print(f"\t\tCursorSize: {console_props.CursorSize}")
        print(f"\t\tFullScreen: {console_props.FullScreen}")
        print(f"\t\tQuickEdit: {console_props.QuickEdit}")
        print(f"\t\tInsertMode: {console_props.InsertMode}")
        print(f"\t\tAutoPosition: {console_props.AutoPosition}")
        print(f"\t\tHistoryBufferSize: {console_props.HistoryBufferSize}")
        print(f"\t\tNumberOfHistoryBuffers: {console_props.NumberOfHistoryBuffers}")
        print(f"\t\tHistoryNoDup: {console_props.HistoryNoDup}")
        print(f"\t\tColorTable: {console_props.ColorTable}")

        return console_props
    except EOFError as e:
        print(f"\tEOF Error: {e}")
        return None


def parse_console_fe_data(fh, c_lnk) -> c_lnk.ConsoleDataBlock:
    console_fe = c_lnk.ConsoleFEDataBlock(fh)

    print(f"\t\tCodePage: {console_fe.CodePage}")

    return console_fe
