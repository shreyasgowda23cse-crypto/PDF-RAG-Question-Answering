import ollama

print("Connecting to Gemma 3...")

response = ollama.chat(
    model="gemma3:4b",
    messages=[
        {
            "role": "user",
            "content": "What is RAG? Explain simply."
        }
    ]
)

print("\nGemma 3 Response:")
print(response["message"]["content"])