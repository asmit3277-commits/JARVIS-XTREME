from core.commands import execute
from ai.client import ask_ai

def process(command):
    # Pehle local commands try karo
    result = execute(command)

    # Agar local command mil gayi
    if result is not None:
        return result

    # Warna AI se pucho
    return ask_ai(command)

