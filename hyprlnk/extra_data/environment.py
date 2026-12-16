from hyprlnk.c_lnk import c_lnk


def parse_environment_variable(fh, c_lnk) -> c_lnk.EnvironmentVariableDataBlock:
    # TODO: Add unit test
    env_variable = c_lnk.EnvironmentVariableDataBlock(fh)

    env_variable.TargetAnsiParsed = env_variable.TargetAnsi.decode(
        "ascii", errors="replace"
    ).strip(chr(0))
    env_variable.TargetUnicodeParsed = env_variable.TargetUnicode.decode(
        "utf-16", errors="replace"
    ).strip(chr(0))

    print(f"\t\tTargetAnsi: {env_variable.TargetAnsiParsed}")
    print(f"\t\tTargetUnicode: {env_variable.TargetUnicodeParsed}")

    return env_variable
