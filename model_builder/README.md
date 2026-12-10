# Model Builder

This folder contains the tools to build the Sunspec models used by the Domoticz SolarEdge_ModbusTCP plugin.

The models are generated from the SunSpec Model Definitions as published here: https://github.com/sunspec/models.

The python files used in the Domoticz SolarEdge_ModbusTCP plugin are generated based on modified json files.
The modifications are mainly textual and in some cases, padding entries have been removed.
The modified json files have not been stored, meaning that the generation of the python models is a one time activity that can not be reproduced by code.

## Run

The `build_models.sh` script generates a specific set of models used in the Domoticz SolarEdge_ModbusTCP plugin.

The `model_builder.py` script does the actual work.
It's not the nicest piece of code, but rather a quickly build app to get going.
Consider this a tool that will be modified along the way to do a one time generation only.
