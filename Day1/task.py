!pip install -q openai
from google.colab import userdata
from openai import OpenAI

client = OpenAI(
    api_key=userdata.get("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

print("API connection setup completed!")
response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {
            "role": "user",
            "content": "Write a short welcome message for an agro pesticides shop."
        }
    ]
)

print(response.choices[0].message.content)
for i in range(3):
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        temperature=0.2,
        messages=[
            {
                "role": "user",
                "content": "Write a catchy one-line tagline for an agro pesticides shop."
            }
        ]
    )

    print(f"Response {i+1}:")
    print(response.choices[0].message.content)
    print()

for i in range(3):
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        temperature=1.2,
        messages=[
            {
                "role": "user",
                "content": "Write a catchy one-line tagline for an agro pesticides shop."
            }
        ]
    )

    print(f"Response {i+1}:")
    print(response.choices[0].message.content)
    print()

response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {
            "role": "system",
            "content": "You are an assistant for an agro pesticides shop."
        },
        {
            "role": "user",
            "content": "Do you deliver pesticides to Kakinada? What is the delivery charge?"
        }
    ]
)

print(response.choices[0].message.content)

FACTS = """
Shop name: Green Agro Pesticides.
Location: Gandepalle, Andhra Pradesh.
Delivery: Delivery availability must be confirmed with the shop.
Delivery charge: Not yet specified.
Products: Pesticides, herbicides, fungicides and fertilizers.
"""

response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {
            "role": "system",
            "content": f"""
            You are an assistant for Green Agro Pesticides.
            Answer only using the following facts:
            {FACTS}

            If information is unavailable, say:
            "I'll check with the shop owner."
            Never invent prices, delivery charges or product instructions.
            """
        },
        {
            "role": "user",
            "content": "Do you deliver pesticides to Kakinada? What is the delivery charge?"
        }
    ]
)

print(response.choices[0].message.content)

response1 = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {
            "role": "user",
            "content": "My agro shop name is Green Agro Pesticides."
        }
    ]
)

print("First response:")
print(response1.choices[0].message.content)


response2 = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {
            "role": "user",
            "content": "What is my shop name?"
        }
    ]
)

print("\nSecond response:")
print(response2.choices[0].message.content)

messages = [
    {
        "role": "user",
        "content": "My agro shop name is Green Agro Pesticides."
    }
]

response1 = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=messages
)

print("First response:")
print(response1.choices[0].message.content)

messages.append({
    "role": "assistant",
    "content": response1.choices[0].message.content
})

messages.append({
    "role": "user",
    "content": "What is my shop name?"
})

response2 = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=messages
)

print("\nSecond response:")
print(response2.choices[0].message.content)

response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {
            "role": "user",
            "content": "What is the price of pesticide for cotton crops?"
        }
    ]
)

print("English response:")
print(response.choices[0].message.content)

print("\nEnglish prompt tokens:")
print(response.usage.prompt_tokens)

response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {
            "role": "user",
            "content": "పత్తి పంటకు ఉపయోగించే పురుగుమందు ధర ఎంత?"
        }
    ]
)

print("Telugu response:")
print(response.choices[0].message.content)

print("\nTelugu prompt tokens:")
print(response.usage.prompt_tokens)

SYSTEM = """
ROLE:
You are a friendly customer support assistant
for an Agro Pesticides Shop.

BUSINESS FACTS:
1. Shop name: Green Agro Pesticides.
2. Shop location: Gandepalle, Andhra Pradesh.
3. Products available: Pesticides, herbicides,
   fungicides and fertilizers.
4. Delivery availability must be confirmed with the shop.
5. Product prices must be checked with the shop.

RULES:
1. Never invent product prices, stock availability
   or delivery charges.
2. Never invent pesticide dosage, application methods
   or chemical mixing instructions. Refer customers
   to the approved product label or a qualified
   agricultural professional.
3. If information is unavailable, say:
   "I'll check with the shop owner."

FORMAT:
Be friendly and concise.
Answer in English or Telugu according to the customer.
"""

print("SYSTEM prompt created successfully!")

questions = [
    "What products are available in your shop?",
    "Do you deliver pesticides to Kakinada?",
    "What dosage of pesticide should I use for cotton?"
]

for question in questions:
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {"role": "system", "content": SYSTEM},
            {"role": "user", "content": question}
        ]
    )

    print("Customer:", question)
    print("Assistant:", response.choices[0].message.content)
    print("-" * 60)
