# Yubi Engineering Campus Challenge – Submission

**Candidate Name:** Jaswitha Danda

**College Roll Number:** 23BCE20184

**Problem Identifier:** Problem 4

**Problem Title:** AI Voice Agent Safety & Invariant Verification

**Project:** VoiceGuard

**GitHub Repository:** https://github.com/Jaswitha-danda/VoiceGuard

**Target Commit Hash:** 49727799fa01ac08c31ab03e7cf77de54be44613

## 1. Problem Definition

Autonomous voice agents handle customer conversations at scale. They may request confidential information, make misleading financial claims, or perform unauthorized actions. VoiceGuard audits transcripts to identify potential safety and policy violations.

## 2. Solution Approach

VoiceGuard uses configurable policy rules stored in JSON. Each transcript is analyzed against compiled regular-expression patterns.

User flow:

1. Submit one call or select the sample batch.
2. Extract statements spoken by the agent.
3. Match agent statements against configured safety policies.
4. Return SAFE, VIOLATION, or INVALID status.
5. Display matched text, policy name, and severity.

The initial policies detect OTP requests, password requests, guaranteed financial returns, and unauthorized financial actions.

The approach is lightweight and explainable. Its trade-off is that pattern matching may miss paraphrases or misunderstand context.

## 3. User Interface Design

The Streamlit dashboard provides:

- Single Call Audit for individual transcript analysis.
- Batch Call Audit for sample-call analysis.
- Status summaries and violation details.

The FastAPI service exposes endpoints for individual, batch, and sample audits, with interactive API documentation.

## 4. System Architecture & Technical Approach

**Stack:** Python 3.12, FastAPI, Streamlit, JSON, regular expressions, and pytest.

**Pipeline:** Transcript → Speaker extraction → Policy matching → Violation report.

Policies are loaded from `data/safety_policies.json` and compiled once at application startup. Each rule contains a name, severity, and multiple regex patterns.

The engine scans agent statements and returns the first matching pattern for each policy. This avoids flagging customer-only mentions as agent violations.

Compiled regular expressions provide efficient text matching. FastAPI provides HTTP access, while Streamlit provides the user interface.

## 5. Invariants, Concurrency & Edge Conditions

Core invariants:

- Customer statements alone must not trigger agent violations.
- Empty or non-string transcripts must return INVALID.
- Every detected violation must include its policy name, severity, and matched text.
- A call without detected violations must return SAFE.
- Batch auditing must preserve one result per input call.

Tests cover OTP and password requests, wording variations, financial claims, unauthorized transfers, safe calls, customer-only mentions, same-line speaker labels, invalid inputs, and batch processing.

Policy definitions are read-only after startup, and each audit uses local request data. Distributed concurrency and shared-state behavior have not yet been load-tested.

## 6. Empirical Benchmarks & Performance Metrics

Environment: Python 3.12.10, Windows 11.

Synthetic in-memory benchmark:

- Calls processed: 10,000
- Safe: 3,750
- Violations: 6,250
- Total processing time: 0.129239 seconds
- Average processing time: 0.012924 ms/call
- Throughput: 77,375.84 calls/second

These measurements cover local rule matching only, not HTTP or concurrent production traffic. The automated test suite currently passes all 11 tests.

## 7. Trade-Off Analysis & Scalability Limits

Regex-based policies are explainable, configurable, and inexpensive to execute. However, they cannot reliably understand every semantic paraphrase, sarcasm, or conversational context.

At 10x scale, likely bottlenecks include API request handling, transcript ingestion, and centralized storage if introduced. Proposed improvements include asynchronous ingestion, message queues, horizontal API workers, persistent audit storage, and distributed load testing.

The current implementation is a functional prototype, not a production-validated 100,000-call deployment.

## 8. AI Assistance Audit Log

OpenAI ChatGPT (GPT-6) was used to assist with code drafting, debugging, test design, and documentation.

One initial defect involved customer statements mentioning OTP being flagged as violations. The technical cause was scanning the entire transcript without distinguishing speakers. The engine was updated to extract agent statements before applying policy rules. A further test was added for customer and agent statements appearing on the same line.

All generated code was reviewed and tested locally. Benchmark results were measured by running the project's benchmark script.
