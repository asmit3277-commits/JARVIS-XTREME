from memory.memory import remember, recall

def execute(command):
    command = command.lower().strip()

    if command in ["hello", "hi", "hey"]:
        return "Hello Boss."

    elif command in ["good morning", "morning"]:
        return "Good Morning Boss."

    elif command == "good night":
        return "Good Night Boss."

    elif command in ["thanks", "thank you"]:
        return "You're welcome, Boss."

    elif command == "who created you":
        return "I was developed by Asmit Sharma."

    elif command == "how are you":
        return "All systems are operational, Boss."

    elif command == "what can you do":
        return "I can remember information and answer commands. More features are coming soon."

    elif command.startswith("remember my name is"):
        name = command.replace("remember my name is", "").strip()
        remember("name", name)
        return "Done Boss. I'll remember your name."

    elif command == "what is my name":
        name = recall("name")
        if name:
            return f"Your name is {name}, Boss."
        return "I don't know your name yet."

    return None
