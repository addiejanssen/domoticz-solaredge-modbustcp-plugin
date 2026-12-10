#!/usr/bin/env python3
"""
SunSpec Device Model builder
"""

import argparse
import json
import keyword
import re
import traceback

header = """SunSpec Device Model

Author:  Addie Janssen (https://addiejanssen.com)
License: MIT

Do not modify this file - it is generated from the SunSpec Model Definitions
as published here: https://github.com/sunspec/models.

Any changes made to this file will be lost on the next generation of the model."""


def to_variable_name(value: str) -> str:
    """Convert text into a lowercase, valid Python variable name."""
    name = re.sub(r"[^a-zA-Z0-9]+", "_", value).strip("_").lower()
    if not name:
        return ""
    if name[0].isdigit():
        name = f"_{name}"
    if keyword.iskeyword(name):
        name += "_"
    return name


def to_class_name(value: str) -> str:
    """Convert text into a valid Python class name in CapWords style."""
    words = re.findall(r"[a-zA-Z0-9]+", value)
    name = "".join(word.capitalize() for word in words)
    if name and name[0].isdigit():
        name = f"_{name}"
    return name


def generate_enum_class(point) -> tuple[str, str, list[str]]:

    result_list: list[str] = []

    class_name: str = to_class_name(point['label'])
    class_type: str = "IntEnum"

    result_list.append(f"class {class_name}({class_type}):")
    result_list.append("    \"\"\"States used by this Device\"\"\"")
    result_list.append("")

    for symbol in point['symbols']:
        name: str = symbol['name']
        value: str = symbol['value']
        result_list.append(f"    {name} = {value}")

    result_list.append("")

    return class_name, class_type, result_list


def generate_bitfield_class(point) -> tuple[str, str, list[str]]:

    result_list: list[str] = []

    class_name: str = to_class_name(point['label'])
    class_type: str = "IntFlag"

    result_list.append(f"class {class_name}({class_type}):")
    result_list.append("    \"\"\"Flags used by this Device\"\"\"")
    result_list.append("")

    for symbol in point['symbols']:
        name: str = symbol['name']
        value: str = symbol['value']
        result_list.append(f"    {name} = {value}")

    result_list.append("")

    return class_name, class_type, result_list



def generate_enums_and_device_map(points) -> tuple[list[str], list[str], list[str], int]:

    enum_list: list[str] = []
    enum_type_list: list[str] = []
    map_list: list[str] = []

    map_list.append("register_map: ClassVar[RegisterMap] = {")
    map_list.append("    **SunSpecDevice.register_map,")

    offset: int = 0
    for point in points:
        size:int = point['size']

        if offset > 1:
            flag: str = ""

            name = to_variable_name(point['name'])

            description:str = point.get('desc', "")

            units:str = point.get('units', "")

            datatype = point['type']
            match datatype:
                case 'int16':
                    sourcetype="ModbusDataType.INT16"
                    targettype="int"
                case 'uint16':
                    sourcetype="ModbusDataType.UINT16"
                    targettype="int"
                case 'int32':
                    sourcetype="ModbusDataType.INT32"
                    targettype="int"
                case 'uint32':
                    sourcetype="ModbusDataType.UINT32"
                    targettype="int"
                case 'acc32':
                    sourcetype="ModbusDataType.UINT32"
                    targettype="int"
                case 'int64':
                    sourcetype="ModbusDataType.INT64"
                    targettype="int"
                case 'uint64':
                    sourcetype="ModbusDataType.UINT64"
                    targettype="int"
                case 'string':
                    sourcetype="ModbusDataType.STRING"
                    targettype="str"
                case 'sunssf':
                    sourcetype="ModbusDataType.INT16"
                    targettype="int"
                case 'enum16':
                    sourcetype="ModbusDataType.UINT16"
                    targettype="int"
                    if "symbols" in point.keys():
                        class_name, class_type, new_enums = generate_enum_class(point)
                        if class_type not in enum_type_list:
                            enum_type_list.append(class_type)
                        enum_list.extend(new_enums)
                        targettype=class_name
                case 'bitfield16':
                    sourcetype="ModbusDataType.UINT16"
                    targettype="int"
                    if "symbols" in point.keys():
                        class_name, class_type, new_enums = generate_bitfield_class(point)
                        if class_type not in enum_type_list:
                            enum_type_list.append(class_type)
                        enum_list.extend(new_enums)
                        targettype=class_name
                case 'bitfield32':
                    sourcetype="ModbusDataType.UINT32"
                    targettype="int"
                    if "symbols" in point.keys():
                        class_name, class_type, new_enums = generate_bitfield_class(point)
                        if class_type not in enum_type_list:
                            enum_type_list.append(class_type)
                        enum_list.extend(new_enums)
                        targettype=class_name
                case _:
                    sourcetype=datatype
                    targettype=None
                    flag = "*"

            scale_factor:str = "\"\""
            if "sf" in point.keys():
                scale_factor:str = f"\"{to_variable_name(point.get('sf', ""))}\""

            map_list.append(f"{flag}    \"{name}\": RegisterMapEntry(")
            map_list.append(f"        offset={offset},")
            map_list.append(f"        size={size},")
            map_list.append("        word_order=ModbusWordOrder.BIG,")
            map_list.append(f"        register_type={sourcetype},")
            map_list.append(f"        python_type={targettype},")
            map_list.append(f"        scaling_item_id={scale_factor},")
            map_list.append(f"        description=\"{description}\",")
            map_list.append("    ),")

        offset += size

    map_list.append("}")

    return enum_list, enum_type_list, map_list, offset


def generate_device_description(id:str, data:dict[str,str]) -> tuple[str, list[str]]:
    """Generate a device description docstring and its source lines."""
    docstring: str = f"Definition for SunSpec Model {id} {data.get("label", "")}"

    result_list: list[str] = []

    result_list.append("device_description: ClassVar[DeviceDescription] = DeviceDescription(")
    result_list.append(f"    id={id},")
    result_list.append(f"    name=\"{data.get("name", "")}\",")
    result_list.append(f"    label=\"{data.get("label", "")}\",")
    result_list.append(f"    description=\"{data.get("desc", "")}\"")
    result_list.append(")")

    return docstring, result_list


if __name__ == "__main__":

    argparser = argparse.ArgumentParser()
    argparser.add_argument("filename", type=str, help="the json file to use")

    args: argparse.Namespace = argparser.parse_args()

    # Opening JSON file
    with open(args.filename) as json_file:
        data = json.load(json_file)

        id = data['id']
        group = data['group']
        points = group['points']

        print('"""')
        print(header)
        print('"""')
        print()

        try:
            docstring, device_description = generate_device_description(id, group)
            enum_list, enum_type_list, device_map, register_count = generate_enums_and_device_map(points)

        except Exception:
            print('"""')
            print()
            print('Exception while converting:')
            traceback_text = traceback.format_exc()
            print(traceback_text)
            print('"""')
            print()
            exit(-1)
            
        if enum_type_list:
            is_first = True
            line = "from enum import"
            for item in enum_type_list:
                if is_first:
                    line += f" {item}"
                    is_first = False
                else:
                    line += f", {item}"
            print(line)

        print("from typing import ClassVar")
        print()
        print("from ..base import DeviceDescription, ModbusDataType, ModbusWordOrder, RegisterMap, RegisterMapEntry")
        print("from .base import SunSpecDevice")
        print()
        print()
        print(f"class SunSpecDeviceModel{id}(SunSpecDevice):")
        print(f"    \"\"\"{docstring}\"\"\"")
        print()

        for line in enum_list:
            print(f"    {line}")

        for line in device_description:
            print(f"    {line}")
        print()

        print(f"    register_count: ClassVar[int] = {register_count}")

        for line in device_map:
            print(f"    {line}")
