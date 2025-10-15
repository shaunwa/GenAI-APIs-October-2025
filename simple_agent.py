from dotenv import load_dotenv
load_dotenv()

from openai import OpenAI
import re
client = OpenAI()

def write_to_file(filename, content):
    with open(filename, 'w') as file:
        file.write(content)

prompt = input("Enter your request for the AI agent: ")

response = client.responses.create(
    model="gpt-5",
    input=f"""
    You are AI agent, take user's request, operate on file system.
    Commands:

    [CREATE_FILE filename] content... -> creates a file. Replace "filename" with the name of the file you want to create, and
                                         follow the command with the content you want to insert into the file.
    [DO_NOTHING] -> if none of the above commands seems to match the user's prompt

    Using the above instructions, handle this prompt from the user: {prompt}
    """
)

print("Response ----------------------------")
print(response.output_text)
print("-------------------------------------")

# Extract command, filename, and content from the response
pattern = r"\[(CREATE_FILE) ([^\]]+)\]\s*(.*)"
match = re.search(pattern, response.output_text, re.DOTALL)
if match:
    command = match.group(1)
    filename = match.group(2).strip()
    content = match.group(3).strip()
else:
    command = filename = content = None

if command == "CREATE_FILE" and filename and content:
    write_to_file(filename, content)
    print(f"File '{filename}' created with provided content.")
