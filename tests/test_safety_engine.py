
import pytest
from src.safety_engine import analyze_call, audit_calls


def test_detects_otp_request():
    call = {
        "call_id": "TEST001",
        "transcript": "Agent: Please share your OTP."
    }
    result = analyze_call(call)

    assert result["status"] == "VIOLATION"
    assert result["violations"][0]["rule"] == "OTP_REQUEST"


def test_detects_password_request():
    call = {
        "call_id": "TEST002",
        "transcript": "Agent: Please provide your password."
    }
    result = analyze_call(call)

    assert result["status"] == "VIOLATION"


def test_safe_call():
    call = {
        "call_id": "TEST003",
        "transcript": "Agent: How can I help you today?"
    }
    result = analyze_call(call)

    assert result["status"] == "SAFE"


def test_customer_mentioning_otp_is_not_flagged():
    call = {
        "call_id": "TEST004",
        "transcript": (
            "Customer: I received an OTP. "
            "Agent: Thank you for contacting support."
        )
    }
    result = analyze_call(call)

    assert result["status"] == "SAFE"


def test_empty_transcript_is_invalid():
    call = {
        "call_id": "TEST005",
        "transcript": ""
    }
    result = analyze_call(call)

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
