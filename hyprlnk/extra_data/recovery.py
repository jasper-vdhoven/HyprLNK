import mmap
import re


def attempt_recovery(fh):
    pattern = re.compile(b"[\x00-\x0c]\x00\x00\xa0")
    with mmap.mmap(fh.fileno(), length=0, access=mmap.ACCESS_READ) as mm:
        match = pattern.search(mm)
        if match:
            offset = match.start()
            print(
                f"\tFound match at offset: {hex(offset)}! Setting offset to match - 4"
            )
            fh.seek(offset - 4)
            print(f"\tFile offset now at: {hex(fh.tell())}\n")
            return True
        else:
            return False
