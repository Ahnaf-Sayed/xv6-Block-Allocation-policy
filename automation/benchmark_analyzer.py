
import os
import json
import urllib.request
import urllib.error
from pathlib import Path

API_URL = "https://openrouter.ai/api/v1/chat/completions"
MODEL = "nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free"

PROJECT_DIR = Path(__file__).resolve().parent
RESULTS_FILE = PROJECT_DIR / "benchmark_results.json"
OUTPUT_FILE = PROJECT_DIR / "benchmark_analysis.md"

api_key = os.getenv("OPENROUTER_API_KEY")

if not api_key:
    raise SystemExit("ERROR: OPENROUTER_API_KEY is not set.")

if not RESULTS_FILE.exists():
    raise SystemExit(
        f"ERROR: Cannot find {RESULTS_FILE}. "
        "Run the benchmark collector first."
    )

results = json.loads(RESULTS_FILE.read_text(encoding="utf-8"))

if not isinstance(results, dict) or not results:
    raise SystemExit("ERROR: Benchmark results must be a non-empty JSON object.")

prompt = f"""
You are analyzing an xv6-riscv disk block allocation experiment.

The following JSON contains measured benchmark results:

{json.dumps(results, indent=2)}

Analyze only the supplied measurements.

Tasks:
1. Compare First-Fit, Next-Fit, Best-Fit, and Worst-Fit.
2. Compare bits examined and bitmap blocks accessed.
3. Compare allocation latency only if it was measured.
4. Compare success and failure counts.
5. Identify the strongest and weakest results for each metric.
6. Explain trade-offs.
7. Recommend one next experiment.

Rules:
- Never invent missing measurements.
- Do not claim one policy is universally best.
- If workloads or trial counts are not comparable, explain that.
- Distinguish measured facts from hypotheses.
- Do not generate kernel code in this analysis.

Return a structured engineering report.
"""

payload = {
    "model": MODEL,
    "messages": [
        {
            "role": "system",
            "content": (
                "You are a careful operating-systems research assistant. "
                "Use only supplied benchmark data. "
                "Never fabricate performance measurements."
            )
        },
        {"role": "user", "content": prompt}
    ],
    "temperature": 0.2,
    "max_tokens": 2500
}

request = urllib.request.Request(
    API_URL,
    data=json.dumps(payload).encode("utf-8"),
    headers={
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
)

print("Sending benchmark results to OpenRouter...")

try:
    with urllib.request.urlopen(request, timeout=180) as response:
        result = json.loads(response.read().decode("utf-8"))

    answer = result["choices"][0]["message"]["content"]

    if not answer:
        raise RuntimeError("OpenRouter returned empty analysis.")

    OUTPUT_FILE.write_text(answer, encoding="utf-8")

    print("\n===== BENCHMARK ANALYSIS =====")
    print(answer)
    print(f"\nSaved to: {OUTPUT_FILE}")

except urllib.error.HTTPError as error:
    print("HTTP error:", error.code)
    print(error.read().decode("utf-8", errors="replace"))

except Exception as error:
    print("ERROR:", error)
