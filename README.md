# Network Data AI Assistant

## Objective
Build a local AI assistant that answers telecom performance
questions using calculated data rather than generated statistics.

## Architecture
User question → Local LLM → JSON parsing → Validation →
Normalization → Pandas calculations → Answer

## Technologies
- Python, pandas, requests
- Ollama and Qwen 2.5 3B
- JSON, regular expressions and automated testing

## Evaluation

| Test suite | Result |
|---|---:|
| Regression tests | 15/15 |
| Independent evaluation | 5/5 |

## Example

You: What is the median 4G speed for Operator B in Jeddah?

Assistant: MEDIAN: 40.64 Mbps (based on 50 tests)

## How to Run

Install Ollama from https://ollama.com/download

```bash
ollama pull qwen2.5:3b
python -m pip install -r requirements.txt
python assistant.py
```

## Run Tests

```bash
python test_tools.py
python test_assistant.py
python evaluate_assistant.py
python final_check.py
```

## Limitations
- Uses 600 synthetic network measurements.
- Supports mean, median, P10 and sample count.
- Language-model interpretation can still fail.
- Evaluation covers a limited number of questions.
- Designed as a local prototype, not a production system.