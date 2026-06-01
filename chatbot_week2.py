
# --- KNOWLEDGE BASE (Dictionary - O(1) lookup) ---
responses = {
    "hello":      "Hey there! How can I help you today?",
    "hi":         "Hi! What's on your mind?",
    "how are you":"I'm just code, but running perfectly! How about you?",
    "what is ai": "AI is software that mimics human intelligence to solve problems.",
    "bye":        "Goodbye! Come back anytime.",
    "help":       "I can answer: hello, hi, how are you, what is ai, bye, help.",
}

# --- MAIN LOOP (Heartbeat) ---
print("Chatbot is online. Type 'bye' or 'exit' to quit.\n")

while True:

    # PHASE 1 — INPUT & SANITIZATION
    raw_input_text = input("You: ")
    clean_input = raw_input_text.lower().strip()

    # EXIT STRATEGY
    if clean_input in ("exit", "bye", "quit"):
        print("Bot: Goodbye! 👋")
        break

    # PHASE 2 — PROCESS (Dictionary lookup with fallback)
    reply = responses.get(clean_input, "I don't understand that yet. Type 'help' to see what I know.")

    # PHASE 3 — OUTPUT
    print(f"Bot: {reply}\n")
