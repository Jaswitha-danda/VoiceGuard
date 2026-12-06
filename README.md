

\# VoiceGuard

\### AI Voice Agent Safety Monitoring and Invariant Verification



VoiceGuard is a configurable safety auditing framework that analyzes voice-agent transcripts and identifies potential policy violations.



\## Candidate Details

\- Name: Jaswitha Danda

\- Roll Number: 23BCE20184

\- Problem: Problem 4 – AI Voice Agent Safety \& Invariant Verification



\## Features

\- Detects OTP and password requests.

\- Detects guaranteed financial returns.

\- Detects unauthorized financial actions.

\- Extracts agent statements separately from customer statements.

\- Supports configurable JSON-based safety policies.

\- Audits individual calls and batches.

\- Provides a FastAPI backend and Streamlit dashboard.

\- Includes automated tests and a performance benchmark.



\## Project Structure



```text

VoiceGuard/

├── data/

│   ├── sample\_calls.json

│   └── safety\_policies.json

├── src/

│   ├── main.py

│   ├── safety\_engine.py

│   └── dashboard.py

├── tests/

│   └── test\_safety\_engine.py

├── benchmark.py

├── run.py

├── requirements.txt

├── README.md

└── SUBMISSION.md

```



\## Requirements

\- Python 3.12

\- Install dependencies:



```powershell

py -3.12 -m pip install -r requirements.txt

```



\## Run the Sample Audit



```powershell

py -3.12 run.py

```



This processes the included sample calls and prints the audit results.



\## Run the API



```powershell

py -3.12 -m uvicorn src.main:app --reload

```



API documentation: http://127.0.0.1:8000/docs



\## Run the Dashboard



Open another terminal:



```powershell

py -3.12 -m streamlit run src/dashboard.py

```



\## API Endpoints



| Method | Endpoint | Purpose |

|---|---|---|

| GET | / | API health check |

| POST | /audit | Audit one call |

| POST | /audit/batch | Audit multiple calls |

| GET | /audit/sample | Audit sample dataset |



\## Run Tests



```powershell

py -3.12 -m pytest -v

```



\## Run Benchmark



```powershell

py -3.12 benchmark.py

```



\## Benchmark Environment



\- Python: 3.12.10

\- Platform: Windows 11

\- Calls: 10,000

\- Processing time: 0.129239 seconds

\- Throughput: 77,375.84 calls/second



These are local in-memory synthetic benchmark results, not production or concurrent-load measurements.



\## Limitations



\- Current detection uses configurable regular-expression policies, not semantic intent understanding.

\- Transcript quality and speaker labels affect detection.

\- The benchmark does not measure network, database, or concurrent processing overhead.

\- Production deployment would require distributed ingestion, persistent audit storage, monitoring, and load testing.



\## Repository



https://github.com/Jaswitha-danda/VoiceGuard

