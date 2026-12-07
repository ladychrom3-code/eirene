import json, urllib.request

def ask(messages):
    data = json.dumps(
        {"model": "eirene", "messages": messages, "stream": False}
    ).encode()
    req = urllib.request.Request(
        "http://localhost:11434/api/chat",
        data=data,
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req) as response:
        return json.load(response)["message"]["content"]

messages = []
print("Hi, I am Eirene. Type quit to stop.")
while True:
    user_text = input("You: ")
    if user_text.lower() == "quit":
        break
    messages.append({"role": "user", "content": user_text})
    reply = ask(messages)
    print("Eirene:", reply)
    messages.append({"role": "assistant", "content": reply})
