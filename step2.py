from dotenv import load_dotenv
import anthropic, datetime

load_dotenv()
client = anthropic.Anthropic()

# 1. The tool: an ordinary Python function
def get_time(city: str) -> str:
    return f"(demo) It's {datetime.datetime.now():%H:%M} in {city}"

# 2. Tools description, which is all the model ever sees of it
TOOLS = [{
    "name": "get_time",
    "description": "Get the current local time in a city",
    "input_schema": {
        "type": "object",
        "properties": {
            "city": {
                "type": "string",
                "description": "City name, e.g. Tokyo"
            }
        },
        "required": ["city"]
    }
}]

FUNCS = {
    "get_time": get_time
}

# 3. The loop
messages = [{
    "role": "user",
    "content": "What time is it in Tokyo and Berlin?"
}]

for step in range(10):
    resp = client.messages.create(model = "claude-haiku-5-5", max_tokens = 1024, tools = TOOLS, messages = messages)
    if resp.stop_reason != "tool_use":
        print("".join(b.text for b in resp.content if b.type == "text"))
        break

    messages.append({"role": "assistant", "content": resp.content})

    results = []
    for block in resp.content:
        if block.type == "tool_use":
            print(f"[step {step}] calling {block.name}({block.input})")
            output = FUNCS[block.name](**block.input)
            results.append({"type": "tool_result", "tool_use_id": block.id, "content": output})

    messages.append({"role": "user", "content": results})