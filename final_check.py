from assistant import answer_question
test_cases = [
    ("How many measurements were collected in Dammam?",
     "SAMPLES: 200 samples (based on 200 tests)"),

    ("Give me 4G P10 for Operator A in Jeddah",
     "P10: 18.02 Mbps (based on 50 tests)"),

    ("Median 5G speed for Operator A in Dammam?",
     "MEDIAN: 256.12 Mbps (based on 50 tests)"),

    ("Count tests for Operator Z in Riyadh",
     "No matching data found."),

    ("What is the jitter in Jeddah?",
     "I cannot answer this type of question.")
]
passed = 0
for question, expected in test_cases:
    actual = answer_question(question)
    if actual == expected:
        passed += 1
    
    print("PASS" if actual == expected else "FAIL", question)
    print(actual,expected)
print(f"Passed: {passed}/{len(test_cases)}")
print(f"Success rate: {passed / len(test_cases):.1%}")