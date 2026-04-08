# Carto Simple Extractor

A simple internal Python tool for doctors to load Carto export data, extract magnetic catheter signals and positions, and export them to Excel.

## Current V1 Features
- Select one patient folder
- Automatically locate Carto export files
- Extract magnetic catheter unipolar signals
- Extract magnetic catheter bipolar signals
- Extract magnetic catheter electrode positions
- Export all extracted data into Excel
- Display sample waveforms in a simple UI

## Input
Carto export folder with files such as:
- `1-Map_P<number>_ECG_Export.txt`
- `1-Map_P<number>_MAGNETIC_20_POLE_A_CONNECTOR_Eleclectrode_Positions.txt`

## Output
Excel file with sheets:
- `unipolar`
- `bipolar`
- `positions`

## Tech Stack
- Python
- Streamlit
- Pandas
- OpenPyXL
- Matplotlib

## Status
V1 in development