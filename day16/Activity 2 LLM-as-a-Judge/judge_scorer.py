import csv
import json
from pathlib import Path
from dotenv import load_dotenv
from google import genai
import os

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

folder = Path(__file__).parent

with open(folder / "human_labels.csv", encoding="utf-8") as file:
    data = list(csv.DictReader(file))

questions = []

for i, row in enumerate(data, start=1):
    questions.append({
        "id": i,
        "question": row["Question"],
        "answerable": row["Answerable"],
        "answer": row["Answer"]
    })

prompt = f"""
You are an evaluator for an HR and IT Policy RAG application.

Evaluate each answer.

Rules:
1. If answerable is True, check whether the answer correctly
   answers the question.
2. If answerable is False, check whether the system correctly
   refuses to answer.
3. Mark Pass for correct answers and appropriate refusals.
4. Mark Fail for incorrect or unsupported answers.
5. Do not invent information.

Return ONLY valid JSON in this format:

{{
  "results": [
    {{
      "id": 1,
      "decision": "Pass",
      "reason": "Short explanation"
    }}
  ]
}}

Evaluate these questions:

{json.dumps(questions, indent=2)}
"""

response = client.models.generate_content(
    model="gemini-3.1-flash-lite",
    contents=prompt
)

result = json.loads(response.text)

print("\nLLM JUDGE RESULTS \n")

agreed = 0

for item in result["results"]:
    row = data[item["id"] - 1]

    human = row["Human_Label"]
    judge = item["decision"]

    if human.lower() == judge.lower():
        agreed += 1

    print("Question:", row["Question"])
    print("Human:", human)
    print("Judge:", judge)
    print("Reason:", item["reason"])
    print("-" * 50)

total = len(data)

print("\n========== CALIBRATION SUMMARY ==========")
print("Total outputs:", total)
print("Judge agrees with human:", agreed)
print("Agreement:", round(agreed / total * 100, 2), "%")