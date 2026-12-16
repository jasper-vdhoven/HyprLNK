import uuid

from hyprlnk.c_lnk import c_lnk


def parse_tracker_block(fh, c_lnk) -> c_lnk.TrackerDataBlock:
    tracker_block = c_lnk.TrackerDataBlock(fh)

    tracker_block.ParsedDroid = []
    for i in tracker_block.Droid:
        tracker_block.ParsedDroid.append(uuid.UUID(int=i))

    tracker_block.ParsedDroidBirth = []
    for i in tracker_block.DroidBirth:
        tracker_block.ParsedDroidBirth.append(uuid.UUID(int=i))

    return tracker_block
