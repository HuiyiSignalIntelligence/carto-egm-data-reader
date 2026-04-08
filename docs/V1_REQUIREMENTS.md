

## Functional Requirements
1. User can choose one patient dataset
2. Program automatically locates the export folder
3. Program detects all `P<number>` ECG files
4. Program detects all `P<number>` magnetic position files
5. Program extracts:
   - magnetic unipolar signals
   - magnetic bipolar signals
   - magnetic catheter positions
6. Program exports extracted data into one Excel file
7. Program displays sample unipolar and bipolar waveforms

## Output Excel Sheets
- `unipolar`
- `bipolar`
- `positions`

## Non-Functional Requirements
- code should be simple and readable
- suitable for internal doctor use
- easy to extend later
- robust to slightly messy txt formatting