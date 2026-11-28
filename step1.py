from dotenv import load_dotenv
import anthropic

load_dotenv()
client = anthropic.Anthropic()

resp = client.messages.create(
    model="claude-haiku-5-5",
    max_tokens=500,
    system="You are a concise, friendly tutor",
    messages=[{"role":"user", "content":"Explain what an AI agente is in two sentences"}]
)

print(resp.content[0].text)
print("Tokens used: ", resp.usage.input_tokens, "in /", resp.usage.output_tokens, "out")