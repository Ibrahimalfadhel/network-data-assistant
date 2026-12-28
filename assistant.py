import pandas as pd
import re
df= pd.read_csv("speedtests.csv")
def get_network_stats(city=None, operator=None, technology=None):
    filtered = df

    if city is not None:
        filtered = filtered[filtered["city"] == city]
    if operator is not None:
        filtered = filtered[filtered["operator"] == operator]
    if technology is not None:
        filtered = filtered[filtered["technology"] == technology]
    if filtered.empty:
        return {"samples": 0, "median_mbps": None,"mean_mbps": None , "p10_mbps": None}
    return {"samples": len(filtered),"median_mbps": round(float(filtered["download_mbps"].median()), 2), "mean_mbps":round(float(filtered["download_mbps"].mean()), 2), "p10_mbps":round(float(filtered["download_mbps"].quantile(0.10)), 2) }

#print(get_network_stats(technology="4G"))
#print(get_median_speed(city="London"))

#connect to AI
from llm import parse_question

#question = "What is the average 4G download speed for Operator B in Jeddah?"
def answer_question(question):
    unsupported_terms = ["latency", "upload", "sinr", "rsrp", "rsrq"]

    if any(term in question.lower() for term in unsupported_terms):
        return "I cannot answer this type of question."
    # Parse the question
    parsed = parse_question(question)
    # Normalize the operator
    required_keys = ["city", "operator", "technology", "metric"]

    if not isinstance(parsed, dict):
        return "I cannot answer this type of question."

    for key in required_keys:
        if key not in parsed:
            return "I cannot answer this type of question."

        if parsed[key] is not None and not isinstance(parsed[key], str):
            return "I cannot answer this type of question."
    technologies = re.findall(r"\b[45]G\b", question, re.IGNORECASE)

    if len(technologies) == 1:
        parsed["technology"] = technologies[0].upper()
    operators = re.findall(r"\bOperator\s+([AB])\b", question, re.IGNORECASE)

    if len(operators) == 1:
        parsed["operator"] = f"Operator {operators[0].upper()}"
    if str(parsed["operator"]).upper() == parsed["technology"]:
        parsed["operator"] = None
    operator_aliases = {
    "A": "Operator A",
    "B": "Operator B"}
    parsed["operator"] = operator_aliases.get(parsed["operator"], parsed["operator"])
    print("Parsed question:", parsed)
    if parsed["technology"] is not None:
        parsed["technology"] = parsed["technology"].strip().upper()
    # Calculate network statistics
    result = get_network_stats(city=parsed["city"],operator=parsed["operator"],technology=parsed["technology"])
    # Select the requested metric
    metric_keys = {
    "median": "median_mbps",
    "mean": "mean_mbps",
    "p10": "p10_mbps",
    "samples": "samples"}
    if (
        parsed["metric"] is None
        and question.lower().strip().startswith("count ")
        and re.search(r"\b(tests|samples|measurements)\b", question, re.IGNORECASE)
        and not re.search(r"\b(distinct|unique)\b", question, re.IGNORECASE)
    ):
        parsed["metric"] = "samples"
    metric = parsed["metric"]
    if metric not in metric_keys:
        return "I cannot answer this type of question."
    if result["samples"] == 0:
        return "No matching data found."
    key = metric_keys[metric]
    value = result[key]
    unit = "samples" if metric == "samples" else "Mbps"                                                   
    return f"{metric.upper()}: {value} {unit} (based on {result['samples']} tests)"

if __name__ == "__main__":
    while True:
        question = input("\nYou: ")

        if question.strip().lower() == "exit":
            break

        print("Assistant:", answer_question(question))