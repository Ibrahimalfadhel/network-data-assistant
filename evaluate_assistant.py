from assistant import answer_question
test_cases = [
    ("How many 5G tests?", "SAMPLES: 300 samples (based on 300 tests)"),
    ("Number of 4G tests in Riyadh?", "SAMPLES: 100 samples (based on 100 tests)"),
    ("Count Dammam Operator A 5G tests", "SAMPLES: 50 samples (based on 50 tests)"),
    ("How many tests for Operator B?", "SAMPLES: 300 samples (based on 300 tests)"),
    ("Median speed across 4G?", "MEDIAN: 39.3 Mbps (based on 300 tests)"),
    ("Average 5G throughput?", "MEAN: 303.58 Mbps (based on 300 tests)"),
    ("Median 4G speed for Operator A in Riyadh?", "MEDIAN: 34.76 Mbps (based on 50 tests)"),
    ("Median 4G speed for Operator B in Dammam?", "MEDIAN: 33.21 Mbps (based on 50 tests)"),
    ("P10 for Operator A 5G in Dammam?", "P10: 116.19 Mbps (based on 50 tests)"),
    ("P10 for Operator B 4G in Riyadh?", "P10: 24.22 Mbps (based on 50 tests)"),
    ("Average upload speed in Riyadh?", "I cannot answer this type of question."),
    ("Compare 4G and 5G average speeds", "I cannot answer this type of question."),
    ("How many distinct technologies are available?", "I cannot answer this type of question."),
    ("Median 5G speed in London?", "No matching data found."),
    ("Maximum download speed in Dammam?", "I cannot answer this type of question.")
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