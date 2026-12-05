# Agent From Scratch (Local, with Ollama)

A minimal tool-using AI agent in plain Python, without any agent framework.
Built while following Unit 1 of the Hugging Face Agents Course.

## How it works

1. The model writes a `Thought` and an `Action` (JSON).
2. Generation stops before `Observation:` so the model cannot invent the result.
3. Python runs the requested tool and sends the result back.
4. The loop repeats until `Final Answer:` (5 steps maximum).

`get_weather` is a dummy tool that always returns the same weather.

## Run

Requirements: Python and [Ollama](https://ollama.com).

```bash
ollama pull qwen3.5:4b
pip install ollama
python agent_ollama.py
```
