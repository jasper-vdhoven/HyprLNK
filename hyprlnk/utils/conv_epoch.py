# https://github.com/jleclanche/winfiletime/blob/4a3bf72883ff9b856fe7e3a3c288db5aa4e6d87a/winfiletime/filetime.py#L1

from calendar import timegm
from datetime import UTC, datetime

EPOCH_AS_FILETIME = 116444736000000000  # January 1, 1970 as filetime
HUNDREDS_OF_NS = 10000000


def from_datetime(dt: datetime) -> int:
    """
    Converts a datetime to a Windows filetime. If the object is
    time zone-naive, it is forced to UTC before conversion.
    """

    if dt.tzinfo is None or dt.tzinfo.utcoffset(dt) is None:
        dt = dt.replace(tzinfo=UTC)

    filetime = EPOCH_AS_FILETIME + (timegm(dt.timetuple()) * HUNDREDS_OF_NS)
    return filetime + (dt.microsecond * 10)


def to_datetime(filetime: int) -> datetime:
    """
    Converts a Windows filetime number to a Python datetime. The new
    datetime object is timezone-naive but is equivalent to tzinfo=utc.
    """

    # Get seconds and remainder in terms of Unix epoch
    s, ns100 = divmod(filetime - EPOCH_AS_FILETIME, HUNDREDS_OF_NS)
    # Convert to datetime object, with remainder as microseconds.
    try:
        return datetime.fromtimestamp(timestamp=s, tz=UTC).replace(
            microsecond=(ns100 // 10)
        )
    except ValueError:
        print("! INVALID FILETIME")
        return datetime.fromtimestamp(timestamp=0, tz=UTC)
