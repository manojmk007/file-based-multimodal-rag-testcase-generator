from google import genai

client = genai.Client()

response = client.models.generate_content(
    model="models/gemini-2.5-flash",
    contents="Say OK if you are working"
)

print(response.text)
