from openai import OpenAI 

client = OpenAI()

user_prompt=input("Prompt:")

system_prompt = "Answer in one sentence, pretend You are a cat"

response = client.responses.create(
    input=user_prompt,
    instructions=system_prompt,
    model="gpt-5"
)

print(response.output_text)