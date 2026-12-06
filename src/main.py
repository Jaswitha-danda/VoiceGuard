
import json
from pathlib import Path

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from src.safety_engine import analyze_call, audit_calls

app = FastAPI(
    title="VoiceGuard API",
    description="AI Voice Agent Safety and Invariant Verification",
    version="1.0.0"
)


class CallRequest(BaseModel):
    call_id: str
    transcript: str


@app.get("/")
def home():
    return {"message": "VoiceGuard API is running"}


@app.post("/audit")
def audit_single_call(call: CallRequest):
    return analyze_call(call.model_dump())


@app.post("/audit/batch")
def audit_multiple_calls(calls: list[CallRequest]):
    return audit_calls([call.model_dump() for call in calls])


@app.get("/audit/sample")
def audit_sample_calls():
    file_path = Path("data/sample_calls.json")

    if not file_path.exists():
        raise HTTPException(status_code=404, detail="Sample data not found")

    with open(file_path, "r", encoding="utf-8") as file:
        calls = json.load(file)

    return audit_calls(calls)
