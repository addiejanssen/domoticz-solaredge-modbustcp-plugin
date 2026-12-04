from enum import IntEnum


class VendorNotImplemented(IntEnum):
    """Vendor NOT IMPLEMENTED values for the various types"""

    INT16 = 0x8000
    UINT16 = 0xFFFF
    INT32 = 0x80000000
    UINT32 = 0xFFFFFFFF
    INT64 = 0x8000000000000000
    UINT64 = 0xFFFFFFFFFFFFFFFF
    FLOAT32 = 0xFF7FFFFF
