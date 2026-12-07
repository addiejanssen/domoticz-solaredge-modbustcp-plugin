from enum import Enum


class VendorNotImplemented(Enum):
    """Vendor NOT IMPLEMENTED values for the various types"""

    INT16 = [0x8000]
    UINT16 = [0xFFFF]
    INT32 = [0x8000, 0x0000]
    UINT32 = [0xFFFF, 0xFFFF]
    INT64 = [0x8000, 0x0000, 0x0000, 0x0000]
    UINT64 = [0xFFFF, 0xFFFF, 0xFFFF, 0xFFFF]
    FLOAT32 = [0xFFFF, 0xFF7F]
