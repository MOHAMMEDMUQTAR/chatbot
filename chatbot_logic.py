from openai import OpenAI

# Initialize the OpenRouter client
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key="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"   # Replace with your API key
)

def get_bot_response(user_input):
    try:
        completion = client.chat.completions.create(
            model="deepseek/deepseek-chat-v3.1:free",
            messages=[
                {"role": "system", "content": "You are a helpful cybersecurity assistant."},
                {"role": "user", "content": user_input}
            ]
        )
        answer = completion.choices[0].message.content
        return answer.strip()
    except Exception as e:
        return "⚠️ Sorry, I am unable to answer right now."
