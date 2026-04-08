# Development Plan

## Step 1
Build file scanner:
- find patient folders
- find export folder
- detect ECG and position files
- pair files by point ID

## Step 2
Build ECG parser:
- parse metadata
- parse channel header
- load signal matrix
- extract magnetic unipolar and bipolar subsets

## Step 3
Build position parser:
- parse electrode number, time, x, y, z
- load as DataFrame

## Step 4
Build Excel exporter:
- export unipolar, bipolar, and positions into separate sheets

## Step 5
Build Streamlit UI:
- choose patient
- run extraction
- preview sample waveforms
- download Excel file