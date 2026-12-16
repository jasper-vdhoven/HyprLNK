import uuid


def parse_uuid_from_bytes(buffer: bytes) -> uuid.UUID:
    """
    Create a UUID object from a bytes object.

    :param buffer: bytes object representing a UUID to be parsed
    :return: a UUID object
    """
    parsed_uuid = uuid.UUID(bytes=buffer)
    return parsed_uuid
