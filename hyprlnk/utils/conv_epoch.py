from datetime import UTC, datetime

# http://support.microsoft.com/kb/167296
# How To Convert a UNIX time_t to a Win32 FILETIME or SYSTEMTIME
EPOCH_AS_FILETIME = 116444736000000000  # January 1, 1970 as MS file time
HUNDREDS_OF_NANOSECONDS = 10000000


def convert_filetime_to_datetime(file_time: int) -> datetime | str:
    try:
        return datetime.fromtimestamp(
            (file_time - EPOCH_AS_FILETIME) / HUNDREDS_OF_NANOSECONDS, tz=UTC
        )
    except ValueError as e:
        print(f"\tProvided FILETIME is invalid. Provided: {file_time} Error: {e}")
        return f"INVALID - '{file_time}'"


def fat_timestamp_to_datetime(fat_timestamp: int) -> datetime | None:
    """
    Converts a 32-bit FAT bits timestamp into a Python datetime object.
    """
    # Split into 16-bit Date and Time components
    fat_date = (fat_timestamp >> 16) & 0xFFFF
    fat_time = fat_timestamp & 0xFFFF

    # Decode Date (Year is offset from 1980)
    year = ((fat_date >> 9) & 0x7F) + 1980
    month = (fat_date >> 5) & 0x0F
    day = fat_date & 0x1F

    # Decode Time (Seconds are stored as seconds // 2)
    hour = (fat_time >> 11) & 0x1F
    minute = (fat_time >> 5) & 0x3F
    second = (fat_time & 0x1F) * 2

    # Handle potential FAT leap second edge case (value of 30 -> 60 seconds)
    # Python's datetime maxes out at 59 seconds
    if second == 60:
        second = 59

    if minute == 60:
        minute = 59

    if month == 12:
        month = 11

    try:
        return datetime(year, month, day, hour, minute, second, tzinfo=UTC)
    except ValueError as e:
        print(
            f"\t\t\tProvided FILETIME is invalid. Provided: {fat_timestamp} Error: {e}"
        )
        return None
