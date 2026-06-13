import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config

EXPECTED_PARTS = ["A", "B", "C", "D", "E", "F", "G", "H", "I"]
RUN_NAME = "inspection_run"

def generate_report():
    target_path = os.path.join(config.CROPS_DIR, RUN_NAME, 'crops')

    if not os.path.exists(target_path):
        print(f"Error: Could not find the folder at: {target_path}")
        return

    detected_folders = [d for d in os.listdir(target_path) if os.path.isdir(os.path.join(target_path, d))]
    missing_parts = [part for part in EXPECTED_PARTS if part not in detected_folders]

    report_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "inspection_report.txt")
    with open(report_path, "w") as f:
        f.write("--- Aircraft Engine Inspection Report ---\n")
        f.write(f"Parts detected: {', '.join(detected_folders)}\n\n")
        if not missing_parts:
            f.write(f"STATUS: PASS - All required components ({', '.join(EXPECTED_PARTS)}) were detected.\n")
        else:
            f.write(f"STATUS: FAIL - Missing components: {', '.join(missing_parts)}\n")

    print("Success! 'inspection_report.txt' has been generated.")
    print(f"Detected: {detected_folders}")

if __name__ == "__main__":
    generate_report()