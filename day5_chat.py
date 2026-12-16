from backend.llm import chat

history = [
    {"role": "system", "content": "You are a friendly tutor. Keep answers under 3 sentences."}
]
total_in = 0

print("Chat started. Type 'quit' to exit.\n")

while True:
    user_input = input("You: ")
    if user_input == "quit":
        break

    # TODO 1: add the user's message to history
    #   hint: history.append({"role": ..., "content": ...})
    history.append({"role": "user", "content": user_input})

    # TODO 2: send the WHOLE history to the model
    #   hint: text, finish, usage = chat(...)
    text, finish, usage = chat(history)

    # TODO 3: print the reply, e.g.  print("AI:", text)
    print("AI:", text )

    # TODO 4: add the AI's reply to history (role is "assistant")
    # history.append({"role": "assistant", "content" : text})

    # TODO 5: add usage.prompt_tokens to total_in, then print it
    #   hint: total_in += ...
    #   print(f"   [this call: {usage.prompt_tokens} tokens in | total so far: {total_in}]\n")
    total_in += usage.prompt_tokens
    print(f" [this call: {usage.prompt_tokens} tokens in | total so far: {total_in}]\n")