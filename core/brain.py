from memory.memory import remember, recall

def process(command):
    command = command.lower().strip()

    if command.startswith("remember my name is"):
        name = command.replace("remember my name is", "").strip()
        remember("name", name)
        return "Done Boss. I'll remember your name."

    elif command == "what is my name":
        name = recall("name")
        if name:
            return f"Your name is {name}, Boss."
        return "I don't know your name yet."

    elif command == "who created you":
        return "I was developed by Asmit Sharma."

    elif command == "how are you":
        return "All systems are operational, Boss."

    return None
