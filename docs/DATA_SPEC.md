# Data Specification

## Folder Structure

Example root path:

`C:\Users\hw1616\Downloads\Dr_zhou\data\carto_data\`

Example patient folder:

`Patient 2022_03_03\Study 1\Export_Study-1-09_22_2022-12-08-01`

Rules:
- root contains multiple patient folders
- each patient folder contains `Study 1`
- each study folder contains one `Export_Study-1-*` folder

---

## ECG Export Files

Pattern:

`1-Map_P<number>_ECG_Export.txt`

Example:

`1-Map_P237_ECG_Export.txt`

Meaning:
- each `P<number>` corresponds to one mapping point / one data segment
- maximum point number varies by patient and should be detected dynamically

### ECG file structure
Typical header contains:
- `ECG_Export_4.0`
- `Raw ECG to MV (gain)=0.003000`
- `Unipolar Mapping Channel=...`
- `Bipolar Mapping Channel=...`
- `Reference Channel=...`

After the header, there is a channel row followed by signal samples.

### Important channel subsets
The file may contain 173 columns total, but for V1 we only extract:

#### Magnetic catheter unipolar channels
- `20A_1(31)` to `20A_20(50)`

#### Magnetic catheter bipolar channels
- `20A_1-2(113)` to `20A_19-20(131)`

Formatting may include irregular spaces, dots, tabs, and alignment characters.

---

## Magnetic Catheter Position Files

Pattern:

`1-Map_P<number>_MAGNETIC_20_POLE_A_CONNECTOR_Eleclectrode_Positions.txt`

Typical columns:
- `Electrode#`
- `Time`
- `X`
- `Y`
- `Z`

Meaning:
- each row contains one electrode position sample
- time length should correspond to the segment duration
- 20 electrodes belong to the magnetic mapping catheter

---

## Optional Metadata
Some point metadata may include fields such as:
- Point ID
- Annotation times
- Impedances Rate

Current assumption:
- `Rate="100"` may indicate a time-related parameter, possibly sampling-related
- this is not yet fully confirmed, so do not hardcode it as the final truth