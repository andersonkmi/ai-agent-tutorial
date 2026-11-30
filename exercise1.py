from dotenv import load_dotenv
import anthropic

load_dotenv()
client = anthropic.Anthropic()

user_input = ""
user_messages = []
while user_input != "quit":
    user_input = input("Type your question here or 'quit' to exit: ")
    user_messages.append({"role": "user", "content": user_input})
    response = client.messages.create(
    model="claude-haiku-5-5",
    max_tokens=500,
    messages=user_messages
    )

    reply = response.content[0].text
    print("Claude: ", reply)
    user_messages.append({"role": "assistant", "content": reply})