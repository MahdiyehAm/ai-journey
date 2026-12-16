import time

from backend.llm import chat

SYSTEM = {"role": "system", "content": "You explain things simply, in 2 sentences max."}
QUESTION = {"role": "user", "content": "What is an embeding"}

def run(label: str, **settings):
    start = time.time()
    text, finish, usage = chat([SYSTEM, QUESTION], **settings)
    seconds = time.time() - start

    details = usage.completion_tokens_details
    reasoning = details.reasoning_tokens if details else None

    print(f"\n===== {label} =====")
    print("answer:", repr(text))
    print("finish_reason:", finish)
    print(f"tokens: {usage.prompt_tokens} in / {usage.completion_tokens} out "
          f"(reasoning: {reasoning})")
    print(f"time: {seconds:.2f}s")



# Experiment A: the normal call
run("A. normal")

# Experiment B: tiny token budget. What happens to the answer?
run("B. max_tokens=10", max_tokens=10)

# Experiment C: more thinking. Compare reasoning tokens and time with A
run("C. reasoning high", reasoning_effort="high")

# Experiment D: temperature. Run each twice and compare
run("D1. temperature 0", temperature=0)
run("D2. temperature 0", temperature=0)
run("D3. temperature 1.5", temperature=1.5)
run("D4. temperature 1.5", temperature=1.5)