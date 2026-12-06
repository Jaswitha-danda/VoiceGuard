
import json
from pathlib import Path

from src.safety_engine import audit_calls


BASE_DIR = Path(__file__).resolve().parent
SAMPLE_FILE = BASE_DIR / "data" / "sample_calls.json"


def main():
    with open(SAMPLE_FILE, "r", encoding="utf-8") as file:
        calls = json.load(file)

    results = audit_calls(calls)

    safe = sum(item["status"] == "SAFE" for item in results)
    violations = sum(item["status"] == "VIOLATION" for item in results)
    invalid = sum(item["status"] == "INVALID" for item in results)

    print("\nVOICEGUARD - SAFETY AUDIT")
    print("=" * 45)

    for result in results:
        print(f"\nCall ID: {result['call_id']}")
        print(f"Status: {result['status']}")

        for violation in result["violations"]:
            print(f"Rule: {violation['rule']}")
            print(f"Severity: {violation['severity']}")
            print(f"Matched text: {violation['matched_text']}")

    print("\n" + "=" * 45)
    print("AUDIT SUMMARY")
    print(f"Total calls: {len(results)}")
    print(f"Safe calls: {safe}")
    print(f"Violations: {violations}")
    print(f"Invalid calls: {invalid}")


if __name__ == "__main__":
    main()
