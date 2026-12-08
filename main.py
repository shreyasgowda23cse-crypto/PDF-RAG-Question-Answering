
from src.generation import generate_answer

print("================================")
print("       MY PDF RAG ASSISTANT")
print("================================")

while True:

    question = input("\nAsk your question (type 'exit' to quit): ")

    if question.lower() == "exit":
        print("Goodbye!")
        break

    answer = generate_answer(question)

    print("\nAI Answer:")
    print(answer)
