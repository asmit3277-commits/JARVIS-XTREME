import json
import os

MEMORY_FILE = "memory/data.json"

if os.path.exists(MEMORY_FILE):
    with open(MEMORY_FILE, "r") as file:
        memory = json.load(file)
else:
    memory = {}

def save_memory():
    with open(MEMORY_FILE, "w") as file:
        json.dump(memory, file, indent=4)

def remember(key, value):
    memory[key] = value
    save_memory()

def recall(key):
    return memory.get(key)
