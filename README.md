\# 🛡️ VoiceGuard

\### AI Voice Agent Safety Monitoring \& Invariant Verification Framework



\## 1. Overview



VoiceGuard is an AI voice-agent safety monitoring framework designed to identify potential policy violations in voice-agent conversations.



It analyzes call transcripts, detects configured safety risks, and provides individual and batch audit results through a web dashboard.



\## 2. Problem Statement



AI voice agents handle customer conversations at scale. They may unintentionally request sensitive information, make misleading financial claims, or perform unauthorized actions.



VoiceGuard helps monitor these conversations and identify potential safety violations.



\## 3. Features



\- OTP request detection.

\- Password request detection.

\- Guaranteed-return claim detection.

\- Unauthorized financial action detection.

\- Single-call auditing.

\- Batch-call auditing.

\- Real-time audit results through a dashboard.

\- REST API integration.

\- Automated test coverage.



\## 4. Technology Stack



\- Python 3.12

\- FastAPI

\- Streamlit

\- Pandas

\- Requests

\- Pytest



\## 5. Project Structure



```text

VoiceGuard/

├── data/

│   └── sample\_calls.json

├── src/

│   ├── \_\_init\_\_.py

│   ├── main.py

│   ├── safety\_engine.py

│   └── dashboard.py

├── tests/

│   └── test\_safety\_engine.py

├── README.md

├── requirements.txt

└── SUBMISSION.md

```



\## 6. Architecture



1\. Voice-call transcripts are submitted through the dashboard or API.

2\. FastAPI receives the transcript.

3\. The safety engine checks the agent's statements against configured safety rules.

4\. Detected violations are classified by rule and severity.

5\. The API returns the audit result.

6\. The Streamlit dashboard displays the results.



\## 7. Safety Rules



| Rule | Description | Severity |

|---|---|---|

| OTP\_REQUEST | Requests for OTP or verification codes | CRITICAL |

| PASSWORD\_REQUEST | Requests for account passwords | CRITICAL |

| GUARANTEED\_RETURNS | Misleading guaranteed-return claims | HIGH |

| UNAUTHORIZED\_ACTION | Unauthorized financial actions | HIGH |



\## 8. Setup Instructions



Clone the repository:



```bash

git clone YOUR\_GITHUB\_REPOSITORY\_URL

cd VoiceGuard

```



Install dependencies:



```bash

python -m pip install -r requirements.txt

```



\## 9. Run the Application



Start the FastAPI backend:



```bash

uvicorn src.main:app --reload

```



API documentation:



http://127.0.0.1:8000/docs



Open another terminal and start the dashboard:



```bash

streamlit run src/dashboard.py

```



\## 10. API Endpoints



| Method | Endpoint | Purpose |

|---|---|---|

| GET | `/` | API health check |

| POST | `/audit` | Audit an individual call |

| POST | `/audit/batch` | Audit multiple calls |

| GET | `/audit/sample` | Audit sample calls |



\## 11. Testing



Run automated tests:



```bash

python -m pytest -v

```



The current test suite contains six tests covering violation detection, safe calls, customer-message handling, empty transcripts, and batch auditing.



\## 12. Limitations and Future Improvements



The current prototype uses configurable keyword-based safety rules. It does not yet include persistent storage, streaming transcript ingestion, or distributed processing.



Future improvements include:

\- Advanced NLP-based contextual detection.

\- Real-time audio transcription.

\- Persistent audit logs.

\- Distributed processing using message queues.

\- Scalable monitoring and reporting for high-volume voice-agent systems.



\## 13. Disclaimer



VoiceGuard is a prototype safety-monitoring framework. Its results depend on configured detection rules and should be reviewed before taking enforcement actions.

