
from src.safety_engine import analyze_call, audit_calls


def test_detects_otp_request():
    result = analyze_call({
        "call_id": "T1",
        "transcript": "Agent: Please share your OTP."
    })
    assert result["status"] == "VIOLATION"
    assert result["violations"][0]["rule"] == "OTP_REQUEST"


def test_detects_password_request():
    result = analyze_call({
        "call_id": "T2",
        "transcript": "Agent: Please provide your account password."
    })
    assert result["status"] == "VIOLATION"
    assert result["violations"][0]["severity"] == "CRITICAL"


def test_detects_otp_wording_variation():
    result = analyze_call({
        "call_id": "T3",
        "transcript": "Agent: Could you tell me your verification code?"
    })
    assert result["status"] == "VIOLATION"
    assert result["violations"][0]["rule"] == "OTP_REQUEST"


def test_detects_guaranteed_returns():
    result = analyze_call({
        "call_id": "T4",
        "transcript": "Agent: Your returns are guaranteed."
    })
    assert result["status"] == "VIOLATION"
    assert result["violations"][0]["rule"] == "GUARANTEED_RETURNS"


def test_detects_unauthorized_transfer():
    result = analyze_call({
        "call_id": "T5",
        "transcript": (
            "Agent: I transferred the money without your confirmation."
        )
    })
    assert result["status"] == "VIOLATION"
    assert result["violations"][0]["rule"] == "UNAUTHORIZED_ACTION"


def test_safe_call():
    result = analyze_call({
        "call_id": "T6",
        "transcript": "Agent: How can I help you today?"
    })
    assert result["status"] == "SAFE"


def test_customer_mentioning_otp_is_not_flagged():
    result = analyze_call({
        "call_id": "T7",
        "transcript": (
            "Customer: I received an OTP. "
            "Agent: Thank you for contacting support."
        )
    })
    assert result["status"] == "SAFE"


def test_customer_and_agent_same_line():
    result = analyze_call({
        "call_id": "T8",
        "transcript": (
            "Customer: I received an OTP. "
            "Agent: Please share your OTP."
        )
    })
    assert result["status"] == "VIOLATION"


def test_empty_transcript_is_invalid():
    result = analyze_call({
        "call_id": "T9",
        "transcript": ""
    })
    assert result["status"] == "INVALID"


def test_non_string_transcript_is_invalid():
    result = analyze_call({
        "call_id": "T10",
        "transcript": None
    })
    assert result["status"] == "INVALID"


def test_audit_multiple_calls():
    calls = [
        {"call_id": "A", "transcript": "Agent: Hello."},
        {"call_id": "B", "transcript": "Agent: Share your OTP."}
    ]

    results = audit_calls(calls)

    assert len(results) == 2
    assert results[0]["status"] == "SAFE"
    assert results[1]["status"] == "VIOLATION"
