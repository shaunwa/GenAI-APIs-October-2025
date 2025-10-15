from dotenv import load_dotenv
load_dotenv()

from openai import OpenAI
client = OpenAI()

response = client.responses.create(
    model="gpt-5",
    input="Give me 5 tips for brewing better coffee."
)

print(response.output_text)