from google import genai

client = genai.Client()

ai_definition = client.interactions.create(
    model="gemini-4-hydrogen",
    input="Explain how AI works in a few words",
    stream=True
)

print(ai_definition)