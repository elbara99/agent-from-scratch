import datetime

import pytz
from smolagents import CodeAgent, LiteLLMModel, tool

CITY_ZONES = {"batna": "Africa/Algiers", "oran": "Africa/Algiers"}


@tool
def get_current_time_in_timezone(timezone: str) -> str:
    """Get the current local time in a timezone.

    Args:
        timezone: IANA timezone name. For Algeria use 'Africa/Algiers'. Never use a city name like 'Batna'.
    """
    timezone = CITY_ZONES.get(timezone.lower(), timezone)
    try:
        tz = pytz.timezone(timezone)
        return datetime.datetime.now(tz).strftime("%Y-%m-%d %H:%M:%S")
    except Exception as e:
        return f"Error: {e}. Unknown timezone. For Algeria use 'Africa/Algiers'."


model = LiteLLMModel(model_id="ollama_chat/qwen3.5:4b", num_ctx=8192)

agent = CodeAgent(tools=[get_current_time_in_timezone], model=model, max_steps=4)

for i in range(5):
    agent.run("what time is it now in batna?")
    steps = sum(1 for s in agent.memory.steps if hasattr(s, "step_number"))
    print("RUN", i + 1, "STEPS", steps)
