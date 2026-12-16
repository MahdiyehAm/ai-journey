import time
from backend.llm import chat, stream

PROMPT = [{"role": "user", "content": "Write a 150-word story about a robot learning to read."}]

# --- Without streaming: wait for everything ---
print("===== WITHOUT streaming =====")
start = time.time()
text, finish, usage = chat(PROMPT)
print(text)
print(f"\n[first text appeared after {time.time() - start:.2f}s]\n")

# --- With streaming: text arrives piece by piece ---
print("===== WITH streaming =====")
start = time.time()
first_piece_time = None

for piece in stream(PROMPT):
    if first_piece_time is None:
        first_piece_time = time.time() - start
    print(piece, end="")

print(f"\n\n[first text appeared after {first_piece_time:.2f}s | "
      f"finished after {time.time() - start:.2f}s]")
