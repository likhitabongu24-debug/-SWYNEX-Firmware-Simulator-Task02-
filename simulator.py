"""Task 02 - Simulate Firmware: local fictional sensor threshold simulator."""
import argparse
import csv
from datetime import datetime
from pathlib import Path

REQUIRED_FIELDS = ["sample_id", "timestamp", "sensor", "value", "threshold", "status"]
SUPPORTED_SENSORS = {"temperature", "voltage", "current"}

def validate_and_simulate(record):
    result = dict(record)
    missing = [f for f in REQUIRED_FIELDS if not str(record.get(f, "")).strip()]
    if missing:
        result["simulator_state"] = "INVALID_INPUT"
        result["simulator_message"] = "Missing required field(s): " + ", ".join(missing)
        return result
    sensor = str(record["sensor"]).strip().lower()
    if sensor not in SUPPORTED_SENSORS:
        result["simulator_state"] = "INVALID_INPUT"
        result["simulator_message"] = f"Unsupported sensor category: {sensor}"
        return result
    try:
        datetime.fromisoformat(str(record["timestamp"]).replace("Z", "+00:00"))
        value, threshold = float(record["value"]), float(record["threshold"])
    except (ValueError, TypeError):
        result["simulator_state"] = "INVALID_INPUT"
        result["simulator_message"] = "Timestamp must be ISO date/time; value and threshold must be numeric"
        return result
    if value > threshold:
        result["simulator_state"] = "ABOVE_THRESHOLD"
        result["simulator_message"] = f"value ({value:g}) is greater than threshold ({threshold:g})"
    else:
        result["simulator_state"] = "WITHIN_THRESHOLD"
        result["simulator_message"] = f"value ({value:g}) is less than or equal to threshold ({threshold:g})"
    return result

def run_csv(input_path, output_path):
    with Path(input_path).open(newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames:
            raise ValueError("Input CSV is empty or has no header.")
        absent = [f for f in REQUIRED_FIELDS if f not in reader.fieldnames]
        if absent:
            raise ValueError("Missing required CSV column(s): " + ", ".join(absent))
        rows = [validate_and_simulate(row) for row in reader]
    fields = REQUIRED_FIELDS + ["simulator_state", "simulator_message"]
    with Path(output_path).open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    return rows

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", default="practice-data.csv")
    parser.add_argument("--output", default="simulated-output.csv")
    args = parser.parse_args()
    result = run_csv(args.input, args.output)
    print(f"Processed {len(result)} record(s).")
    for state in ("WITHIN_THRESHOLD", "ABOVE_THRESHOLD", "INVALID_INPUT"):
        print(f"{state}: {sum(r['simulator_state'] == state for r in result)}")
    print(f"Output written to: {args.output}")
