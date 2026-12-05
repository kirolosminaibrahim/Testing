import ollama

while True:
    text = input("You: ")
    if text.lower() == "bye":
        break
    reply = ollama.chat(
        model="llama3.2:1b",
        messages=[
            {
                "role": "system",
                "content": "Respond to the user briefly and concisely. The user's name is Kirolos"
            },
            {
                "role": "user",
                "content": str(text)
            }
        ],
        options={"temperature": 0.2}
    )
    
    print("AI: " + reply.message.content)