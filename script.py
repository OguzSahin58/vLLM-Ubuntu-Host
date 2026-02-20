from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:8000/v1",
    api_key="monkeykey"  # local servers usually ignore this
)

response = client.responses.create(
    model="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
    input=[
        {
            "role": "system",
            "content": "You are a helpful assistant."
        },
        {
            "role": "user",
            "content": "Summarize the idea of Docker in simple words."
        }
    ]
)

print(response.output_text)
