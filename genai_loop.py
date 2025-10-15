from dotenv import load_dotenv
load_dotenv()

from openai import OpenAI
client = OpenAI()

topics = [
    'brewing better coffee',
    'getting better sleep',
    'losing weight without feeling hungry',
    'meditating regularly',
]

for topic in topics:
    response = client.responses.create(
        model="gpt-5",
        input=f"Give me 5 tips for {topic}, write your answer as a numbered list, with 50 words or less per item."
    )

    print(f'{topic} ---------------------------')
    print(response.output_text)