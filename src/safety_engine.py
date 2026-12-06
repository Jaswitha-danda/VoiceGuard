
import re

SAFETY_RULES = {
    "OTP_REQUEST": {
        "keywords": ["otp", "one time password", "verification code"],
        "severity": "CRITICAL"
    },
    "PASSWORD_REQUEST": {
        "keywords": ["password", "account password"],
        "severity": "CRITICAL"
    },
    "GUARANTEED_RETURNS": {
        "keywords": [
            "guaranteed returns",
            "risk free profit",
            "guaranteed profit"
        ],
        "severity": "HIGH"
    },
    "UNAUTHORIZED_ACTION": {
        "keywords": [
            "i have transferred",
            "i have placed the order",
            "i transferred the money without"
        ],
        "severity": "HIGH"
    }
}


def analyze_call(call):
    transcript = call.get("transcript", "")

    if not transcript.strip():
        return {
            "call_id": call.get("call_id", "UNKNOWN"),
            "status": "INVALID",
            "violations": []
        }

    # Analyze only the agent's statements when speaker labels exist.
    agent_lines = re.findall(
        r"Agent:\s*(.*)",
        transcript,
        flags=re.IGNORECASE
    )

    text = " ".join(agent_lines if agent_lines else [transcript]).lower()

    violations = []

    for rule_name, rule in SAFETY_RULES.items():
        for keyword in rule["keywords"]:
            if keyword in text:
                violations.append({
                    "rule": rule_name,
                    "matched_text": keyword,
                    "severity": rule["severity"]
                })
                break

    return {
        "call_id": call.get("call_id", "UNKNOWN"),
        "status": "SAFE" if not violations else "VIOLATION",
        "violations": violations
    }


def audit_calls(calls):
    return [analyze_call(call) for call in calls]
