import io
import uuid

from hyprlnk.c_lnk import c_lnk
from hyprlnk.ole.oleps import parse_typed_property_value_int


def parse_property_store(fh, c_lnk, logger) -> c_lnk.PropertyStoreDataBlock:
    # TODO: write unit test
    # TODO: finish implementation
    property_store = c_lnk.PropertyStoreDataBlock(fh)
    prop_store_buf = io.BytesIO(bytearray(property_store.Data))

    progress = 0
    store_items = []

    while progress < (property_store.BlockSize - 12):
        logger.debug(
            f"Current offset: {hex(prop_store_buf.tell())} | Pre-SerialisedPropertyStorage"
        )
        item, item_size = parse_serialised_data_block(buf=prop_store_buf, logger=logger)
        store_items.append(item)
        progress += item_size

    property_store.StoreItems = store_items

    return property_store


def parse_serialised_data_block(buf: io.BytesIO, logger):
    if buf.read(4) == b"\x00\x00\x00\x00":
        print("\tReached end of prop store")
        return None, 0
    buf.seek(buf.tell() - 4)

    item = c_lnk.SerialisedPropertyStorage(buf)
    serial_pstore_buffer = io.BytesIO(bytearray(item.Data))
    # Update progress into prop store buffer
    item_size: int = item.StorageSize
    # Parse and store UUID/CLSID/GUID/etc.
    item.UUID = uuid.UUID(int=item.FormatID)
    print(f"\tUUID: {item.UUID}")

    logger.debug(f"Current offset: {hex(buf.tell())} | Post-SerialisedPropertyStorage")

    print(f"\tStorage Size: {item.StorageSize} | Version: {hex(item.Version)}")
    if item.Version != 0x53505331:
        print("\tVersion does not match required value of: 0x53505331 !!")

    if item.UUID == uuid.UUID(int=0xD5CDD5052E9C101B939708002B2CF9AE):
        print("\tProperty Store UUID type: Serialised Property Value (String Name)")
        item.prop_value = c_lnk.SerialisedPropertyValueStringName(buf)
        return item, item_size
    else:
        serial_progress = 0
        print("\tProperty Store UUID type: Serialised Property Value (Integer Name)")
        while serial_progress < (
            item.StorageSize - 28
        ):  # StorageSize - header size up to this point:
            logger.debug(
                f"Current offset: {hex(serial_pstore_buffer.tell())} | Pre-SerialisedPropertyValueIntegerName"
            )
            item.prop_value = c_lnk.SerialisedPropertyValueIntegerName(
                serial_pstore_buffer
            )
            serial_progress += item.prop_value.ValueSize

            logger.debug(
                f"Current offset: {hex(serial_pstore_buffer.tell())} | Post-SerialisedPropertyValueIntegerName"
            )

            print(
                f"\tValueSize: {item.prop_value.ValueSize} | ID: {item.prop_value.ID}"
            )

            item.prop_value.Value.ParsedData = parse_typed_property_value_int(
                c_lnk=c_lnk, property_value=item.prop_value
            )
            print(f"\t\tParsed Value: {item.prop_value.Value.ParsedData}")

    return item, item_size
