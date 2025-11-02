import openai

openai.api_key = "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
"

response = openai.ChatCompletion.create(
    model="gpt-4o-mini",
    messages=[{"role": "user", "content": "Xin chào, bạn là ai?"}]
)

print(response.choices[0].message.content)
