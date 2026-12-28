import requests
import json

def ask_llm(question):
    response = requests.post(
        "http://localhost:11434/api/chat",
        json={
            "model": "qwen2.5:3b",
            "messages": [{"role": "user", "content": question}],
            "format": "json",
            "options": {"temperature": 0},
            "stream": False
            
        },
        timeout=180
    )
    response.raise_for_status()
    return response.json()["message"]["content"]

#print(ask_llm("Explain SINR in one sentence."))
#print(parsed["city"])
#print(parsed["metric"])


def parse_question(question):
    # Build your existing prompt here
    prompt = (
    "Extract city, operator, technology and metric as JSON. "
    "Use null for unspecified filters. "
    "Supported metrics: mean (average speed), median, p10, "
    "samples (number of tests or measurements). "
    "Speed means download speed unless otherwise specified. "
    "Latency, upload speed, comparisons and other requests "
    "must use metric unsupported. "
    "Do not calculate anything. "
    f"Question: {question}")
    # Add the user's question dynamically
   
    # Return the parsed JSON dictionary
    #raw = ask_llm(prompt)
    #print("Raw response:", raw)
    #return json.loads(raw)
    return json.loads(ask_llm(prompt))
