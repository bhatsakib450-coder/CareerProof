from gemini_service import client

print("Connecting to Gemini...")

response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents="Say hello to CareerProof in one short sentence."
)

print("Gemini Response:")
print(repr(response.text))
print("Test completed!")