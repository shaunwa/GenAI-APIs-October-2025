from dotenv import load_dotenv
load_dotenv()

import anthropic

client = anthropic.Anthropic()
message = client.messages.create(
    model="claude-sonnet-4-5",
    max_tokens=1024,
    messages=[
        {"role": "user", "content": "Are there any trees in michigan that you can tap for syrup besides the sugar maple?"}
    ]
)
print(message.content)