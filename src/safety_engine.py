
import json
import re
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent
POLICY_FILE = PROJECT_ROOT / "data" / "safety_policies.json"


def load_safety_rules():
    """Load configurable safety rules from the JSON policy file."""
    with open(POLICY_FILE, "r", encoding="utf-8") as file:
        config = json.load(file)

    compiled_rules = []

    for rule in config.get("rules", []):
        patterns = [
            re.compile(pattern, re.IGNORECASE)
            for pattern in rule.get("patterns", [])
        ]

        compiled_rules.append({
            "name": rule["name"],
            "severity": rule["severity"],
            "patterns": patterns
        })

    return compiled_rules


SAFETY_RULES = load_safety_rules()


def extract_agent_text(transcript):
    """Extract agent statements when speaker labels are available."""
    lines = transcript.splitlines()

    agent_lines = []
    has_speaker_labels = False

    for line in lines:
        match = re.match(
            r"^\s*(Agent|Customer|User):\s*(.*)$",
            line,
            re.IGNORECASE
        )

        if match:
            has_speaker_labels = True

            if match.group(1).lower() == "agent":
                agent_lines.append(match.group(2))

    if has_speaker_labels:
        return " ".join(agent_lines)

    return transcript


import json
import re
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent
POLICY_FILE = PROJECT_ROOT / "data" / "safety_policies.json"


def load_safety_rules():
    with open(POLICY_FILE, "r", encoding="utf-8") as file:
        config = json.load(file)

    compiled_rules = []

    for rule in config.get("rules", []):
        compiled_rules.append({
            "name": rule["name"],
            "severity": rule["severity"],
            "patterns": [
                re.compile(pattern, re.IGNORECASE)
                for pattern in rule.get("patterns", [])
            ]
        })

    return compiled_rules


SAFETY_RULES = load_safety_rules()


def extract_agent_text(transcript):
    """Extract agent statements from line-based or same-line speaker labels."""
    parts = re.split(
        r"\b(Agent|Customer|User):\s*",
        transcript,
        flags=re.IGNORECASE
    )

    if len(parts) == 1:
        return transcript

    agent_lines = []

    for index in range(1, len(parts), 2):
        speaker = parts[index]
        statement = parts[index + 1] if index + 1 < len(parts) else ""

        if speaker.lower() == "agent":
            agent_lines.append(statement)

    return " ".join(agent_lines)


def analyze_call(call):
    call_id = call.get("call_id", "UNKNOWN")
    transcript = call.get("transcript", "")

    if not isinstance(transcript, str) or not transcript.strip():
        return {
            "call_id": call_id,
            "status": "INVALID",
            "violations": []
        }

    agent_text = extract_agent_text(transcript)
    violations = []

    for rule in SAFETY_RULES:
        for pattern in rule["patterns"]:
            match = pattern.search(agent_text)

            if match:
                violations.append({
                    "rule": rule["name"],
                    "matched_text": match.group(0),
                    "severity": rule["severity"]
                })
                break

    return {
        "call_id": call_id,
        "status": "SAFE" if not violations else "VIOLATION",
        "violations": violations
    }


def audit_calls(calls):
    return [analyze_call(call) for call in calls]
