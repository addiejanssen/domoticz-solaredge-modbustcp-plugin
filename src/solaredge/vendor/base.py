from typing import ClassVar

from domo.logging import DomoLog, LogLevels
from pymodbus.client import ModbusTcpClient

from ..base import Device, RegisterMap, RegisterMapEntry
from .constants import VendorNotImplemented


class VendorDevice(Device):
    """This is the base class for Vendor specific, read non-SunSpec devices."""

    register_map: ClassVar[RegisterMap] = {
        **Device.register_map,
    }

    def get(self, key: str) -> int | float | str | list[bool] | list[int] | list[float] | None:
        """
        This is the vendor specific get() function which checks for
        vendor specific not implemented values.
        """
        target_value = None
        not_implemented: bool = False

        if self._registers and key in self.register_map.keys():
            map_entry: RegisterMapEntry = self.register_map[key]

            converted_value = super().get(key)

            if converted_value is not None:
                if isinstance(converted_value, int):
                    if map_entry.register_type == ModbusTcpClient.DATATYPE.INT16 and abs(converted_value) == VendorNotImplemented.INT16:
                        not_implemented = True
                    if map_entry.register_type == ModbusTcpClient.DATATYPE.UINT16 and abs(converted_value) == VendorNotImplemented.UINT16:
                        not_implemented = True
                    if map_entry.register_type == ModbusTcpClient.DATATYPE.INT32 and abs(converted_value) == VendorNotImplemented.INT32:
                        not_implemented = True
                    if map_entry.register_type == ModbusTcpClient.DATATYPE.UINT32 and abs(converted_value) == VendorNotImplemented.UINT32:
                        not_implemented = True
                    if map_entry.register_type == ModbusTcpClient.DATATYPE.INT64 and abs(converted_value) == VendorNotImplemented.INT64:
                        not_implemented = True
                    if map_entry.register_type == ModbusTcpClient.DATATYPE.UINT64 and abs(converted_value) == VendorNotImplemented.UINT64:
                        not_implemented = True
                elif isinstance(converted_value, float):
                    if map_entry.register_type == ModbusTcpClient.DATATYPE.FLOAT32 and abs(converted_value) == VendorNotImplemented.FLOAT32:
                        not_implemented = True

            if not_implemented:
                DomoLog(level=LogLevels.DEBUG, message=f"  {self.__class__.__name__}.get({key}) got a NOT_IMPLEMENTED")
            else:
                target_value = converted_value

        return target_value
