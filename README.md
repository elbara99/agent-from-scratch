# Agents From Scratch (Local, with Ollama)

Small experiments with tool-using AI agents, built while following the
Hugging Face Agents Course (Unit 1 and Unit 2). Everything runs locally with
Ollama, so no paid API is needed.

| File | What it is |
|---|---|
| `agent_ollama.py` | An agent written from scratch in plain Python, no framework |
| `smol_agent.py` | The same idea with `smolagents` (`CodeAgent`) and a time tool |

## 1. Agent from scratch (`agent_ollama.py`)

1. The model writes a Thought and an Action (JSON).
2. Generation stops before `Observation:` so the model cannot invent the result.
3. Python runs the requested tool and sends the result back.
4. The loop repeats until `Final Answer:` (5 steps maximum).

Tool errors are caught and sent back to the model as an observation, so the
program does not crash. `get_weather` is a dummy tool.

## 2. smolagents version (`smol_agent.py`)

A `CodeAgent` with one tool, `get_current_time_in_timezone`. A small test
asks "what time is it now in batna?" 5 times and counts the agent steps.

Improvements made to the tool after a first failure (the model tried the
invalid timezone `Africa/Batna`):

- a `CITY_ZONES` dictionary that maps city names to `Africa/Algiers`
- a clearer docstring that says what to use for Algeria
- an error message that suggests the right timezone

### Results (qwen3.5:4b, 5 runs, 2026-12-09)

| Run | Steps | Notes |
|---|---|---|
| 1 | 2 | Correct timezone on the first try |
| 2 | 2 | Correct timezone on the first try |
| 3 | 3 | First step was empty, then correct |
| 4 | 3 | Correct call, one extra step before the final answer |
| 5 | 2 | Correct timezone on the first try |

The tool was called with `Africa/Algiers` in 5/5 runs, and 3/5 runs finished
in the minimum 2 steps. This is a small sample on a small model. I did not
re-run the old version of the tool with the same test, so this does not prove
that the changes caused the improvement.

## Run

```bash
ollama pull qwen3.5:4b
pip install ollama "smolagents[litellm]" pytz
python agent_ollama.py
python smol_agent.py
```

Make sure Ollama is running first (`ollama serve`).

## Notes

- `CodeAgent` executes code written by the model. Only run it locally for
  experiments, and use a sandbox for anything real.
- Never commit tokens. `.env` and `.venv/` are in `.gitignore`.
