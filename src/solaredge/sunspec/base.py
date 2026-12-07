from typing import ClassVar

from domo.logging import DomoLog, LogLevels
from pymodbus.client import ModbusTcpClient

from ..base import Device, DeviceDescription, ModbusDataType, ModbusWordOrder, RegisterMap, RegisterMapEntry
from .constants import SunSpecNotImplemented


class SunSpecDevice(Device):
    """
    Every SunSpec Model has an id and a length field.
    This is used as the base class for all SunSpec models
    to prevent that we need to add this to each model class.
    """

    register_count: ClassVar[int] = 2
    register_map: ClassVar[RegisterMap] = {
        **Device.register_map,
        "id": RegisterMapEntry(
            offset=0,
            size=1,
            word_order=ModbusWordOrder.BIG,
            register_type=ModbusDataType.UINT16,
            python_type=int,
            scaling_item_id="",
            description="Model identifier",
        ),
        "l": RegisterMapEntry(
            offset=1,
            size=1,
            word_order=ModbusWordOrder.BIG,
            register_type=ModbusDataType.UINT16,
            python_type=int,
            scaling_item_id="",
            description="Model length",
        ),
    }

    def get(self, key: str) -> int | float | str | list[bool] | list[int] | list[float] | None:
        """
        This is the SunSpec specific get() function which checks for
        SunSpec not implemented values.
        """
        result = None
        not_implemented_value: list[int]|None = None

        if self._registers and key in self.register_map.keys():
            map_entry: RegisterMapEntry = self.register_map[key]
            registers: list[int] = self._registers[map_entry.offset : map_entry.offset + map_entry.size]

            match map_entry.register_type:
                case ModbusTcpClient.DATATYPE.INT16:
                    not_implemented_value = SunSpecNotImplemented.INT16.value
                case ModbusTcpClient.DATATYPE.UINT16:
                    not_implemented_value = SunSpecNotImplemented.UINT16.value
                case ModbusTcpClient.DATATYPE.INT32:
                    not_implemented_value = SunSpecNotImplemented.INT32.value
                case ModbusTcpClient.DATATYPE.UINT32:
                    not_implemented_value = SunSpecNotImplemented.UINT32.value
                case ModbusTcpClient.DATATYPE.INT64:
                    not_implemented_value = SunSpecNotImplemented.INT64.value
                case ModbusTcpClient.DATATYPE.UINT64:
                    not_implemented_value = SunSpecNotImplemented.UINT64.value
                case ModbusTcpClient.DATATYPE.FLOAT32:
                    not_implemented_value = SunSpecNotImplemented.FLOAT32.value
                case _:
                    not_implemented_value = None

            if not_implemented_value and registers == not_implemented_value:
                DomoLog(level=LogLevels.DEBUG, message=f"  {self.__class__.__name__}.get({key}) got a NOT_IMPLEMENTED")
            else:
                result = super().get(key)

        return result


class SunSpecSupportIdentifier(SunSpecDevice):
    """
    This is a specific class for checking if an inverter supports SunSpec or not
    """

    register_count: ClassVar[int] = 2
    register_map: ClassVar[RegisterMap] = {
        "identifier": RegisterMapEntry(
            offset=0,
            size=2,
            word_order=ModbusWordOrder.BIG,
            register_type=ModbusDataType.STRING,
            python_type=str,
            scaling_item_id="",
            description="Static SunSpec Identifier",
        ),
    }


class SunSpecDeviceUnknownModel(SunSpecDevice):
    """Not yet implemented SunSpec Model"""

    device_description: ClassVar[DeviceDescription] = DeviceDescription(
        id=0, name="unknown", label="Unknown", description="This SunSpec Model is not included in this software yet."
    )
