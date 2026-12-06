
import json
import platform
import sys
import time

from src.safety_engine import audit_calls

with open("data/sample_calls.json", "r", encoding="utf-8") as file:
    samples = json.load(file)

# Create 10,000 test calls using the sample transcripts.
calls = [
    {
        "call_id": f"BENCH-{i}",
        "transcript": samples[i % len(samples)]["transcript"]
    }
    for i in range(10000)
]

# Warm-up
audit_calls(calls[:100])

start = time.perf_counter()
results = audit_calls(calls)
elapsed = time.perf_counter() - start

total = len(results)
violations = sum(r["status"] == "VIOLATION" for r in results)
safe = sum(r["status"] == "SAFE" for r in results)

print("VOICEGUARD BENCHMARK")
print("--------------------")
print("Python:", sys.version.split()[0])
print("Platform:", platform.platform())
print("Total calls:", total)
print("Safe calls:", safe)
print("Violations:", violations)
print(f"Total processing time: {elapsed:.6f} seconds")
print(f"Average time per call: {(elapsed / total) * 1000:.6f} ms")
print(f"Throughput: {total / elapsed:.2f} calls/second")
