from hyprlnk.c_lnk import c_lnk


def parse_icon_environment(fh, c_lnk) -> c_lnk.IconEnvironmentDataBlock:
    # TODO: Add unit test
    icon_environment = c_lnk.IconEnvironmentDataBlock(fh)
    icon_environment.TargetAnsiParsed = icon_environment.TargetAnsi.decode(
        "ascii", errors="ignore"
    )
    icon_environment.TargetUnicodeParsed = icon_environment.TargetUnicode.decode(
        "utf-16", errors="ignore"
    )
    clean_ansi = icon_environment.TargetAnsiParsed.strip("\x00")
    print(f"\t\tTarget ANSI: '{clean_ansi}'")
    clean_unicode = icon_environment.TargetUnicodeParsed.strip("\x00")
    print(f"\t\tTarget Unicode: '{clean_unicode}'")
    return icon_environment
