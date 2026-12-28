from assistant import answer_question

test_cases = [
    ("How many tests do we have?", "SAMPLES: 600 samples (based on 600 tests)"),
    ("Average speed for 4G?", "MEAN: 46.1 Mbps (based on 300 tests)"),
    ("Average latency in Jeddah?", "I cannot answer this type of question.")
]
for question, expected in test_cases:
    actual = answer_question(question)
    print("PASS" if actual == expected else "FAIL", question)
    print(actual,expected)