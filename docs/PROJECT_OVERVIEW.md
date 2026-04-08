# Project Overview

## Background
Doctors receive Carto export folders containing electrogram and catheter position data in multiple text files. These files are difficult to inspect manually.

## Goal
Build a simple tool that allows doctors to:
1. choose one patient dataset
2. extract key magnetic catheter data
3. export structured data into Excel
4. preview sample waveforms

## Target Users
- electrophysiology doctors
- research collaborators
- engineers validating exported Carto data

## V1 Scope
V1 only focuses on:
- magnetic catheter unipolar signals
- magnetic catheter bipolar signals
- magnetic catheter electrode positions
- sample waveform preview
- Excel export

## Out of Scope for V1
- RF data analysis
- contact force analysis
- 3D mapping reconstruction
- activation time annotation
- automatic clinical interpretation