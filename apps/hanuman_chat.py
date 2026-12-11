import json
import os
from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError

MODEL = "qwen2.5:3b"
API_URL = "http://localhost:11434/api/chat"

MEMORY_FOLDER = r"E:\HANUMAN_AI\memory"
MEMORY_FILE = os.path.join(MEMORY_FOLDER, "chat_history.json")

os.makedirs(MEMORY_FOLDER, exist_ok=True)

# Load previous conversation, if one exists
try:
    with open(MEMORY_FILE, "r", encoding="utf-8") as file:
        messages = json.load(file)
        print("Loaded messages:", len(messages))

    print("Previous conversation loaded.")
except FileNotFoundError:
    messages = []
    print("Starting a new conversation.")
except json.JSONDecodeError:
    messages = []
    print("Memory file was unreadable. Starting a new conversation.")


def save_memory():
    with open(MEMORY_FILE, "w", encoding="utf-8") as file:
        json.dump(messages, file, ensure_ascii=False, indent=2)


print("\nHANUMAN AI - Memory Prototype")
print("Powered by Qwen2.5 3B through Ollama")
print("Type /exit to quit.\n")

while True:
    prompt = input("You: ").strip()

    if prompt.lower() == "/exit":
        print("HANUMAN AI: Goodbye!")
        break

    if not prompt:
        continue

    messages.append({"role": "user", "content": prompt})

    request_data = {"model": MODEL, "messages": messages, "stream": False}

    request = Request(
        API_URL,
        data=json.dumps(request_data).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    try:
        with urlopen(request, timeout=300) as response:
            result = json.loads(response.read().decode("utf-8"))

        answer = result["message"]["content"]
        print(f"\nHANUMAN AI: {answer}\n")

        messages.append({"role": "assistant", "content": answer})
        save_memory()

    except HTTPError as error:
        print(f"HTTP error: {error.code} - {error.reason}")
    except URLError as error:
        print(f"Could not connect to Ollama: {error.reason}")
    except TimeoutError:
        print("The request took too long. Try again.")