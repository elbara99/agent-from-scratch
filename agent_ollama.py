import sys
import ollama

sys.stdout.reconfigure(encoding="utf-8")

MODEL = "qwen3.5:4b"

SYSTEM_PROMPT = """Answer the question. You have one tool:
get_weather: Get the weather in a location, args: {"location": {"type": "string"}}

To use it, write a JSON blob:
{"action": "get_weather", "action_input": {"location": "Batna"}}

Use this format:
Question: the question
Thought: what to do (one action at a time)
Action: the JSON blob
Observation: the tool result
... (repeat if needed)
Final Answer: the answer
"""

def get_weather(location):
    return f"The weather in {location} is sunny with low temperatures."

def ask(messages, stop=None):
    r = ollama.chat(
        model=MODEL,
        messages=messages,
        think=False,
        options={"stop": stop or [], "temperature": 0, "num_predict": 300},
    )
    return r["message"]["content"]

import json, re

messages = [
    {"role": "system", "content": SYSTEM_PROMPT},
    {"role": "user", "content": "What's the weather in Batna?"},
]

TOOLS = {"get_weather": get_weather}

for step in range(5):  # at most 5 steps
    # the model thinks
    output = ask(messages, stop=["Observation:"])
    print(output)
    messages.append({"role": "assistant", "content": output})

    # stop when it is done
    if "Final Answer:" in output:
        break

    try:
        # find the JSON in the text
        match = re.search(r"\{.*\}", output, re.DOTALL)
        if match is None:
            raise ValueError("No JSON found. Write an Action or a Final Answer.")
        data = json.loads(match.group())

        # run the requested tool
        tool = TOOLS[data["action"]]
        result = tool(**data["action_input"])
    except Exception as e:
        result = f"Error: {e}"

    print("Observation:", result)

    # send the result back in a new message
    messages.append({"role": "user", "content": f"Observation: {result}"})
else:
    print("Reached the step limit without a Final Answer")
