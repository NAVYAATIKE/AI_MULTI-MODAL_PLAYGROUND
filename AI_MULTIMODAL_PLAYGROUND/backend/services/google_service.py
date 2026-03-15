from google import genai

client = genai.Client(api_key="API_KEY")

def generate_google(prompt):

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text
