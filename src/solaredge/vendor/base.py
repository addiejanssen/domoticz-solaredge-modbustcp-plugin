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
        result = None
        not_implemented_value: list[int]|None = None

        if self._registers and key in self.register_map.keys():
            map_entry: RegisterMapEntry = self.register_map[key]
            registers: list[int] = self._registers[map_entry.offset : map_entry.offset + map_entry.size]

            match map_entry.register_type:
                case ModbusTcpClient.DATATYPE.INT16:
                    not_implemented_value = VendorNotImplemented.INT16.value
                case ModbusTcpClient.DATATYPE.UINT16:
                    not_implemented_value = VendorNotImplemented.UINT16.value
                case ModbusTcpClient.DATATYPE.INT32:
                    not_implemented_value = VendorNotImplemented.INT32.value
                case ModbusTcpClient.DATATYPE.UINT32:
                    not_implemented_value = VendorNotImplemented.UINT32.value
                case ModbusTcpClient.DATATYPE.INT64:
                    not_implemented_value = VendorNotImplemented.INT64.value
                case ModbusTcpClient.DATATYPE.UINT64:
                    not_implemented_value = VendorNotImplemented.UINT64.value
                case ModbusTcpClient.DATATYPE.FLOAT32:
                    not_implemented_value = VendorNotImplemented.FLOAT32.value
                case _:
                    not_implemented_value = None

            if not_implemented_value and registers == not_implemented_value:
                DomoLog(level=LogLevels.DEBUG, message=f"  {self.__class__.__name__}.get({key}) got a NOT_IMPLEMENTED")
            else:
                result = super().get(key)

        return result
