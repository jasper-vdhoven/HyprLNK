import logging
from argparse import ArgumentParser
from logging import Logger
from sys import exit as sys_exit

from dissect.cstruct import hexdump, u32

from hyprlnk.c_lnk import c_lnk
from hyprlnk.extra_data.console import parse_console_data, parse_console_fe_data
from hyprlnk.extra_data.darwin import parse_darwin_data
from hyprlnk.extra_data.environment import parse_environment_variable
from hyprlnk.extra_data.icon_environment import parse_icon_environment
from hyprlnk.extra_data.known_folder import parse_known_folder
from hyprlnk.extra_data.property_store import parse_property_store
from hyprlnk.extra_data.recovery import attempt_recovery
from hyprlnk.extra_data.shim import parse_shim_data_block
from hyprlnk.extra_data.special_folder import parse_special_folder
from hyprlnk.extra_data.tracker_data import parse_tracker_block
from hyprlnk.extra_data.vista_and_above import parse_vista_and_above
from hyprlnk.link_info.link_info import parse_link_info
from hyprlnk.link_info.link_target_list import parse_link_target_list
from hyprlnk.lnk_header import parse_lnk_header
from hyprlnk.misc.string_data import parse_string_data
from hyprlnk.misc.uplnk_classes import LNK, AnalysisMessage
from hyprlnk.utils.strings import parse_nbt_string


class HyprLNK:
    def __init__(self, infile, log_level) -> None:
        self.infile = infile
        self.logger: Logger = logging.getLogger("uplnk")
        self.failure_state = False
        self.file_size = 0
        self.messages = []
        self.errors = []
        logging.basicConfig(level=log_level)

    def main(self) -> LNK:
        with open(self.infile, "rb") as fh:
            link_info = None
            link_target_list = None

            # Quick and dirty way to get the file size
            curr_pos = fh.tell()
            self.file_size = fh.seek(0, 2)
            fh.seek(curr_pos)

            header = parse_lnk_header(fh=fh, c_lnk=c_lnk)

            lf = header.LinkFlags
            if lf.HasLinkTargetIDList == 1:
                # TODO: branch this out into its own section as Link Target is *not* part of the header
                link_target_list, link_messages, link_errors = parse_link_target_list(
                    fh=fh, c_lnk=c_lnk, file_size=self.file_size
                )
                if len(link_messages) > 0:
                    self.messages.append(link_messages)

                if len(link_errors) > 0:
                    self.errors.append(link_messages)

            if lf.HasLinkInfo == 1:
                link_info = parse_link_info(fh=fh, c_lnk=c_lnk)
                if (
                    link_info.LinkInfoFlags.VolumeIDAndLocalBasePath == 1
                    and link_info.LinkInfoHeaderSize > 0x24
                ):
                    # TODO: implement proper Unicode parsing
                    link_info.LocalBasePathUnicode = parse_nbt_string(fh)

                if link_info.LinkInfoHeaderSize > 0x24:
                    # TODO: implement proper Unicode parsing
                    link_info.CommonPathSuffixUnicode = parse_nbt_string(fh)

            # Parse String Data
            print("String Data:")
            string_data_items = parse_string_data(fh=fh, link_flags=lf)

            # Parse Extra Data
            # Get remaining bytes as we are nearing EOF and don't want to overrun
            print("\nExtra Data:")

            curr_pos = fh.tell()
            fh.seek(0, 2)
            eof = fh.tell()
            fh.seek(curr_pos)

            extra_data_block = []
            successful_start = False
            while True:
                curr_pos = fh.tell()
                if (eof - curr_pos) == 4:
                    u32(fh.read(4), endian="little")
                    break
                block_header = c_lnk.BlockHeader(fh)

                if block_header.BlockSize == 0:
                    print(f"\n\t@{hex(fh.tell())} Reached end of ExtraData block")
                    break

                fh.seek(fh.tell() - 8)
                print(
                    f"\t@{hex(fh.tell())} BlockSize: {block_header.BlockSize} | BlockSignature: {block_header.BlockSignature}"
                )
                match block_header.BlockSignature:
                    case c_lnk.BlockSignature.ENVIRONMENT_PROPS:
                        env_variable_data = parse_environment_variable(
                            fh=fh, c_lnk=c_lnk
                        )
                        extra_data_block.append(env_variable_data)
                        successful_start = True
                    case c_lnk.BlockSignature.CONSOLE_PROPS:
                        console_props = parse_console_data(
                            fh=fh, c_lnk=c_lnk, block_header=block_header
                        )
                        if console_props is not None:
                            extra_data_block.append(console_props)
                            successful_start = True

                        if not successful_start:
                            break
                    case c_lnk.BlockSignature.TRACKER_PROPS:
                        tracker_block = parse_tracker_block(fh=fh, c_lnk=c_lnk)
                        print(f"\t\tDroid UUIDs: {tracker_block.ParsedDroid}")
                        print(f"\t\tDroidBirth UUIDs: {tracker_block.ParsedDroidBirth}")

                        extra_data_block.append(tracker_block)
                        successful_start = True
                    case c_lnk.BlockSignature.CONSOLE_FE_PROPS:
                        console_fe = parse_console_fe_data(fh=fh, c_lnk=c_lnk)
                        extra_data_block.append(console_fe)
                        successful_start = True
                    case c_lnk.BlockSignature.SPECIAL_FOLDER_PROPS:
                        special_folder_props = parse_special_folder(fh=fh, c_lnk=c_lnk)
                        extra_data_block.append(special_folder_props)
                        successful_start = True
                    case c_lnk.BlockSignature.DARWIN_PROPS:
                        darwin_data = parse_darwin_data(fh=fh, c_lnk=c_lnk)
                        extra_data_block.append(darwin_data)
                        successful_start = True
                    case c_lnk.BlockSignature.ICON_ENVIRONMENT_PROPS:
                        icon_env_prop = parse_icon_environment(fh=fh, c_lnk=c_lnk)
                        extra_data_block.append(icon_env_prop)
                        successful_start = True
                    case c_lnk.BlockSignature.SHIM_PROPS:
                        shim_data = parse_shim_data_block(fh=fh, c_lnk=c_lnk)
                        extra_data_block.append(shim_data)
                        successful_start = True
                    case c_lnk.BlockSignature.PROPERTY_STORE_PROPS:
                        property_store = parse_property_store(
                            fh=fh, c_lnk=c_lnk, logger=self.logger
                        )
                        extra_data_block.append(property_store)
                        successful_start = True
                    case c_lnk.BlockSignature.KNOWN_FOLDER_PROPS:
                        known_folder = parse_known_folder(fh=fh, c_lnk=c_lnk)
                        extra_data_block.append(known_folder)
                        successful_start = True
                    case c_lnk.BlockSignature.VISTA_AND_ABOVE_IDLIST_PROPS:
                        vista_and_above_idlist = parse_vista_and_above(
                            fh=fh, c_lnk=c_lnk
                        )
                        extra_data_block.append(vista_and_above_idlist)
                        successful_start = True
                    case _:
                        print(
                            f"\t\tUnknown header!! - Signature: {block_header.BlockSignature}) | Size: {block_header.BlockSize}"
                        )
                        if not successful_start:
                            print("\t\tAttempting recovery ...")
                            if not attempt_recovery(fh):
                                print(
                                    "\t\tExtra Data fields not present, nothing to recover for!"
                                )
                                self.failure_state = True
                                # Rewind 8 bytes to get more bytes in debug output if relevant
                                fh.seek(fh.tell() - 8)
                                break
                            print("Attempting recovery ...")
                            attempt_recovery(fh)
                        else:
                            print(
                                "\t\tExiting Extra Data section as there has been a successful start parsing Extra Data"
                            )
                            break

            if len(extra_data_block) == 0 or (
                isinstance(extra_data_block[0], int) and extra_data_block[0] == 0
            ):
                print("\tNo Extra Data present in LNK")

            """
            Check whether we still have remaining data left as an 'overlay' at the end of the LNK. The LNK has a defined
            length and the ExtraData section _should_ be the last entry. If there is remaining data, we _deeply care_
            what this data could possibly be
            """
            remaining_bytes = self.file_size - fh.tell()
            remaining_data = None
            if remaining_bytes > 0:
                self.messages.append(
                    AnalysisMessage(
                        level="WARN",
                        message=f"{remaining_bytes} Remaining bytes detected past end of LNK file",
                    )
                )
                print(
                    f"\n!! {remaining_bytes} Remaining bytes detected past end of LNK file"
                )
                remaining_data = fh.read(remaining_bytes)
                hexdump(remaining_data)

        print("\nDone!")

        lnk_class = LNK(
            header=header,
            link_target_id_list=link_target_list,
            link_info=link_info,
            string_data=string_data_items,
            extra_data=extra_data_block,
            has_remaining_bytes=remaining_bytes > 0,
            remaining_bytes=remaining_data,
        )

        if self.failure_state:
            print("Encountered errors whilst parsing, check output!!")

        return lnk_class


if __name__ == "__main__":
    ap = ArgumentParser(description="UpLNK - LNK parser and analyser")
    ap.add_argument(
        "-i",
        "--input",
        required=True,
        help="path to LNK to process",
        metavar="/path/to/file.lnk",
    )
    ap.add_argument(
        "--log-level",
        choices=["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"],
        default="INFO",
        help="Set logging level",
        required=False,
    )

    args = ap.parse_args()

    hyprlnk = HyprLNK(infile=args.input, log_level=args.log_level)

    result = hyprlnk.main()

    sys_exit(0)
