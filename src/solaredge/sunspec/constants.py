from enum import Enum


class SunSpecNotImplemented(Enum):
    """SunSpec NOT IMPLEMENTED values for the various types"""

    INT16 = [0x8000]
    UINT16 = [0xFFFF]
    INT32 = [0x8000, 0x0000]
    UINT32 = [0xFFFF, 0xFFFF]
    INT64 = [0x8000, 0x0000, 0x0000, 0x0000]
    UINT64 = [0xFFFF, 0xFFFF, 0xFFFF, 0xFFFF]
    FLOAT32 = [0x7FC0, 0x0000]


SUNSPEC_IDENTIFIER: str = "SunS"
SUNSPEC_BASE_ADDRESS: int = 40000  # 0x9c40 - this is where the SunSpec map should start
