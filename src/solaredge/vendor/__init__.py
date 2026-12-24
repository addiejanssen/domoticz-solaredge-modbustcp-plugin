from domo.logging import DomoLog, LogLevels

from ..base import Device, SolarEdge
from ..sunspec import SunSpecDeviceModel701
from .battery import VendorBattery
from .powercontrol import VendorPowerControl

__all__: list[str] = [
    "VendorBattery",
    "scan",
]

VENDOR_POWER_CONTROL_BASE_ADDRESS = 61440

VENDOR_BATTERY_BASE_ADDRESS = 57600
VENDOR_BATTERY_BLOCK_LENGTH = 256
VENDOR_BATTERY_COUNT = 2


def scan(inverter: SolarEdge, device_id: int, device_list: list[Device]) -> None:
    """
    Check if the inverter supplies Vendor specific devices.
    If successful, returns a list with Devices.
    """
    # Every SolarEdge inverter comes with Power Control
    device_list.append(VendorPowerControl(inverter=inverter, device_id=device_id, address=VENDOR_POWER_CONTROL_BASE_ADDRESS))

    # Batteries are optional though
    # Based on community feedback, it looks like all inverters that support a battery also return a SunSpecDeviceModel701 device
    # When an inverter does not return a SunSpecDeviceModel701 device we assume that it can not support batteries and skip scanning for them
    scan_for_battery: bool = any(
        isinstance(device, SunSpecDeviceModel701)
        for device in device_list
    )

    if scan_for_battery:
        # At least one of the two models was found.
        battery_index = 0
        while battery_index < VENDOR_BATTERY_COUNT:
            address: int = VENDOR_BATTERY_BASE_ADDRESS + (battery_index * VENDOR_BATTERY_BLOCK_LENGTH)

            device = VendorBattery(inverter=inverter, device_id=device_id, address=address)
            if device.read():
                da: int = device.get("da")  # type: ignore
                if da and da > 0 and da != 255:
                    # 255 should indicate "no battery", however, some inverters
                    # return valid values, although there's no battery attached.
                    # So, we check if there's a manufacturer name as well.

                    mn: str = device.get("mn")  # type: ignore
                    if mn:
                        # We have a valid device address and a manufacturer name.
                        device_list.append(device)
                battery_index += 1
    else:
        DomoLog(level=LogLevels.NORMAL, message="Skip scanning for batteries as require SunSpec devices are missing.")
