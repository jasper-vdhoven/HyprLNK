def get_remaining_bytes(fh) -> int:
    """
    Get remaining bytes from a buffer of bytes.

    :param fh: File handle like buffer object to parse for bytes.
    :return: an integer representing the number of bytes left in the buffer
    """
    curr_pos = fh.tell()
    file_size = fh.seek(0, 2)
    fh.seek(curr_pos)

    return file_size - curr_pos
