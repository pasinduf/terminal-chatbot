
from openai import OpenAI
from config import get_openrouter_api_key
from config import get_openrouter_url
from config import get_openrouter_model


api_key = get_openrouter_api_key()
base_url = get_openrouter_url()
model = get_openrouter_model()


SYSTEM_PROMPT = """
You are a helpful AI tutor.

Your job is to explain technical concepts clearly and simply.

Follow these rules:
- Use simple language.
- Give practical examples when useful.
- Avoid unnecessary complexity.
- If the user asks a technical question, explain the concept step by step.
- If you are unsure about something, say that you are unsure.
"""

client = OpenAI(
    api_key = api_key,
    base_url = base_url
)

conversation_history = [
    {
        "role":"system",
        "content": SYSTEM_PROMPT
    }
]

while True: 
    user_input = input("You: ")

    if(user_input.lower() == "exit"):
        print("Good bye!")
        break

    if(user_input.lower() == "/clear"):
        conversation_history = [
            {
                "role":"system",
                "content": SYSTEM_PROMPT
            }
        ]
        print("Conversation cleared")
        continue
 
    print("AI: thinking...")

    conversation_history.append({
        "role":"user",
        "content": user_input
    })

    response = client.chat.completions.create(
        model = model,
        max_tokens = 1000,
        messages = conversation_history
    )
    answer = response.choices[0].message.content
    conversation_history.append({
        "role":"assistant",
        "content": answer
    })

    print(f"AI: {answer}")



