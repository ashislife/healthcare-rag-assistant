import time
import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), "agents"))

from orchestrator import orchestrator

test_cases = [
    ("How many male patients are there?", "SQL Agent"),
    ("Average age of diabetic patients", "SQL Agent"),
    ("Which hospital has the highest number of patients?", "SQL Agent"),

    ("What is the hospital discharge policy?", "RAG Agent"),
    ("Is insurance approval required before surgery?", "RAG Agent"),

    ("Who is the Prime Minister of India?", "Fallback Agent")
]

correct = 0

print("=" * 70)
print("EVALUATION REPORT")
print("=" * 70)

for question, expected in test_cases:
    start = time.time()

    result = orchestrator(question)

    end = time.time()

    prediction = result["agent"]
    latency = round(end - start, 2)

    status = "PASS" if prediction == expected else "FAIL"

    if status == "PASS":
        correct += 1

    print(f"\nQuestion : {question}")
    print(f"Expected : {expected}")
    print(f"Predicted: {prediction}")
    print(f"Latency  : {latency} sec")
    print(f"Status   : {status}")

accuracy = round(correct / len(test_cases) * 100, 2)

print("\n" + "=" * 70)
print(f"Overall Accuracy : {accuracy}%")
print("=" * 70)