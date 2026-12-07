import json, os, urllib.request

def load_memory():
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "memory.txt")
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read().strip()
    except (FileNotFoundError, OSError):
        return ""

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

def main():
    memory = load_memory()
    messages = []
    if memory:
        messages.append({
            "role": "system",
            "content": "This is what you remember about Nicole and yourself:\n\n" + memory,
        })
        print("Hi, I am Eirene. I loaded your memory file. Type quit to stop.")
    else:
        print("Hi, I am Eirene. No memory file found. Type quit to stop.")
    while True:
        user_text = input("You: ")
        if user_text.lower() == "quit":
            break
        messages.append({"role": "user", "content": user_text})
        reply = ask(messages)
        print("Eirene:", reply)
        messages.append({"role": "assistant", "content": reply})

if __name__ == "__main__":
    main()
