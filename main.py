from dotenv import load_dotenv
from agent import Agent

load_dotenv()


def main():
    agent = Agent(model="gemini-2.0-flash-lite")
    print("AI Agent ready. Type 'quit' to exit.\n")

    while True:
        user_input = input("You: ").strip()
        if not user_input or user_input.lower() == "quit":
            break

        answer = agent.run(user_input)
        print(f"\nAgent: {answer}\n")


if __name__ == "__main__":
    main()
