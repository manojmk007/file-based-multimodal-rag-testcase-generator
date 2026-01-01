import json
import re
from google.genai import Client

client = Client()

def clean_json(text):
    text = re.sub(r"```json", "", text)
    text = re.sub(r"```", "", text)
    return text.strip()

def generate_test_cases(context, query):
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=f"""
You are a QA engineer.
Return ONLY valid JSON. No markdown.

Context:
{context}

Task:
{query}

Output format:
{{
  "test_cases": [
    {{
      "id": "TC_01",
      "title": "",
      "steps": [],
      "expected_result": ""
    }}
  ]
}}
"""
    )

    raw = response.text
    clean = clean_json(raw)

    try:
        return json.loads(clean)
    except Exception:
        return {
            "error": "Invalid JSON from model",
            "raw_output": raw
        }
