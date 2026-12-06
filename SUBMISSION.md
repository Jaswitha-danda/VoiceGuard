\# Yubi Engineering Campus Challenge Submission



\## 1. Candidate Details

\- \*\*Name:\*\* Jaswitha Danda

\- \*\*College:\*\* VIT-AP University

\- \*\*Roll Number:\*\* \[Enter your college roll number]

\- \*\*Problem Statement:\*\* Problem 4 – AI Voice Agent Safety \& Invariant Verification

\- \*\*Project Name:\*\* VoiceGuard



\## 2. Problem Definition

Autonomous voice agents handle customer conversations at scale. They may violate safety policies by requesting sensitive information, making misleading financial promises, or performing unauthorized actions.



VoiceGuard is designed to audit voice-agent call transcripts and identify potential safety violations automatically.



\## 3. Approach and Use Case

VoiceGuard uses a rule-based safety engine to inspect voice-agent transcripts. It checks configured safety rules and returns the call ID, audit status, matched rule, and severity.



The framework supports:

\- Individual call auditing.

\- Batch auditing of multiple calls.

\- Detection of OTP requests.

\- Detection of password requests.

\- Detection of guaranteed-return claims.

\- Detection of potentially unauthorized actions.

\- A dashboard for monitoring audit results.



When speaker labels are available, the current prototype focuses on statements made by the agent.



\## 4. Architecture

The project uses:



\- \*\*Python:\*\* Core safety detection logic.

\- \*\*FastAPI:\*\* REST API for single and batch audits.

\- \*\*Streamlit:\*\* Monitoring dashboard.

\- \*\*Pandas:\*\* Displaying batch audit results.

\- \*\*Pytest:\*\* Automated testing.



\*\*System Flow:\*\*



Voice Call Transcript → FastAPI → Safety Engine → Rule Evaluation → Audit Result → Dashboard



\## 5. Invariants and Edge Cases

The implementation follows these checks:



1\. Every submitted call receives an audit result.

2\. Empty transcripts are marked INVALID.

3\. Calls without configured rule matches are marked SAFE.

4\. Calls containing configured violations are marked VIOLATION.

5\. Customer statements are ignored when clearly separated by speaker labels.

6\. Batch auditing returns one result for each submitted call.



Automated tests cover OTP detection, password detection, safe calls, customer mentions, empty transcripts, and batch auditing.



\## 6. Testing and Performance



The project includes six automated tests using Pytest 9.0.2. All six tests passed.



A local synthetic benchmark was conducted using 10,000 sample calls.



\*\*Benchmark Environment:\*\*

\- Python: 3.12.10

\- Operating System: Windows 11

\- Total calls processed: 10,000

\- Safe calls: 3,750

\- Violations: 6,250

\- Total processing time: 0.039731 seconds

\- Average processing time: 0.003973 ms per call

\- Measured throughput: 251,692 calls per second



These measurements represent local in-memory processing of synthetic transcripts. They do not establish production-scale performance or prove support for 100,000 real daily calls. Network latency, concurrent requests, storage, and deployment overhead were not included.



\## 7. Trade-offs and Scalability



The rule-based approach is simple, explainable, and fast for configured patterns. However, it may miss violations expressed using unfamiliar wording and may require additional rules as policies evolve.



Future improvements include:

\- Semantic and context-aware violation detection.

\- Configurable safety policies.

\- Persistent audit storage.

\- Distributed batch processing.

\- Real-time transcript streaming.

\- Monitoring and alerting for high-severity violations.



\## 8. AI Assistance Audit Log



AI assistance was used during development for code drafting, debugging, and test design.



An initial detection implementation contained a case-sensitivity issue. The transcript was converted to lowercase, but some configured keywords were not. This caused a violation phrase to be missed.



The issue was identified during testing and corrected by normalizing the keywords.



The detection logic was also improved to focus on agent statements when speaker labels are available. An additional test verifies that an OTP mentioned only by the customer is not incorrectly flagged.



All generated logic was reviewed and tested during implementation.



\## 9. Submission Links



\- \*\*GitHub Repository:\*\* https://github.com/Jaswitha-danda/VoiceGuard

\- \*\*Frozen Commit SHA:\*\* fc47dd587cca4dc07a56f656f58ede64a9cc5dde

