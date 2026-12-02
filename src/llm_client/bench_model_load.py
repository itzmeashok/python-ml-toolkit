import httpx
import time
from llm_client.constants import DEFAULT_ENDPOINT, DEFAULT_MODEL

# this is added to ensure that the first call is true cold start
import subprocess
subprocess.run(["ollama", "stop", DEFAULT_MODEL], check=True)

def raw_chat(endpoint, model, keep_alive, messages):
    body = {
        "model": model,
        "messages": messages,
        "options": {"temperature": 0.7},
        "stream": False,
        "keep_alive": keep_alive,
    }
    t0 = time.perf_counter()
    r = httpx.post(endpoint, json=body, timeout=httpx.Timeout(120.0))
    r.raise_for_status()
    elapsed = time.perf_counter() - t0
    data = r.json()
    return elapsed, data.get("load_duration", 0) / 1e9  # ns → s

MESSAGES = [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "Say hello in one word."},
]

results = {}

# (a) Cold start — model is unloaded, keep_alive=0
results["a_cold_keep0"] = raw_chat(DEFAULT_ENDPOINT, DEFAULT_MODEL, 0, MESSAGES)

# (b) Warm repeat — model was just unloaded by keep_alive=0,
#     so this is ALSO cold (reloads every time)
results["b_warm_keep0"] = raw_chat(DEFAULT_ENDPOINT, DEFAULT_MODEL, 0, MESSAGES)

# (c) Warm repeat — keep_alive="5m" keeps model resident,
#     so the second call hits a warm model
results["c_warm_keep5m"] = raw_chat(DEFAULT_ENDPOINT, DEFAULT_MODEL, "5m", MESSAGES)

# Second call to (c) to demonstrate warm hit
results["c_warm_repeat"] = raw_chat(DEFAULT_ENDPOINT, DEFAULT_MODEL, "5m", MESSAGES)

print(f"{'Scenario':<20} {'Total (s)':>10} {'Load (s)':>10}")
print("-" * 42)
for k, (total, load) in results.items():
    print(f"{k:<20} {total:>10.3f} {load:>10.3f}")