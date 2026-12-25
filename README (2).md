# SWYNEX Task 02 – Simulate Firmware

## Project overview
This project simulates firmware logic for sensor readings. It reads sample data, compares each sensor value with its threshold, and produces a separate output file with the calculated threshold state.

## Files
- `simulator.py` – Python simulator implementation.
- `mock-input.json` – supplied mock input data.
- `practice-data-from-mock-input.csv` – CSV working input prepared from the mock input.
- `simulated-output.csv` – simulator output.
- `Task02_Simulate_Firmware_Sheets.xlsx` – workbook containing the execution summary, input, output, and validation evidence.
- `Task02_Simulate_Firmware_Report.docx` – project report.

## Threshold rule
For this simulation, a reading greater than its threshold is labelled `ABOVE_THRESHOLD`. A reading equal to or below its threshold is labelled `WITHIN_THRESHOLD`. This is a documented simulation assumption.

## Run
Use Python 3. Run:

```bash
python simulator.py
```

Follow the input/output file names and run instructions in the script if your local setup uses a different working directory.

## Notes
The original input is kept separate from the generated output. Sensor units and physical operating ranges are not assumed where they are not specified in the supplied data.
