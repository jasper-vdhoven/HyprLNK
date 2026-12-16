from hyprlnk.c_lnk import c_lnk


def parse_darwin_data(fh, c_lnk) -> c_lnk.DarwinDataBlock:
    darwin_data = c_lnk.DarwinDataBlock(fh)

    darwin_data.ParsedAnsi = darwin_data.DarwinDataAnsi.decode(
        "ascii", errors="replace"
    )
    darwin_data.ParsedUnicode = darwin_data.DarwinDataUnicode.decode(
        "utf-16", errors="replace"
    )

    print(f"\t\tParsed Ansi: '{darwin_data.ParsedAnsi.strip(chr(0))}'")
    print(f"\t\tParsed Unicode: '{darwin_data.ParsedUnicode.strip(chr(0))}'")

    return darwin_data
