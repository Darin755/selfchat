from ollama import chat

messages = [
    {"role": "system", "content": "You are to respond as if you are a human talking to a old friend. Important: Only respond with a single message at a time, keep your responses less than a few sentences and do not use markdown."},
    {"role": "user", "content": "Person 0: I know it has been a while but how have you been recently?"}
    ]

print(messages[1]["content"])

for i in range(1,8):
    response = chat(
        #model='granite4.1:3b',
        model='gemma4:e4b',
        messages=messages,
        think=False
    )
    messages.append({"role": "user", "content": ("Person %d: " % (i%2))+response.message.content})
    print()
    print(messages[len(messages)-1]["content"])


