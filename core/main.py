from memory.memory import remember, recall

print("J.A.R.V.I.S. X.T.R.E.M.E.")
print("System Online.")

while True:
    cmd = input("Boss > ").strip().lower()

    if cmd == "remember":
        key = input("What should I remember? ")
        value = input("Value: ")
        remember(key, value)
        print("JARVIS > Done Boss.")

    elif cmd == "recall":
        key = input("What do you want to recall? ")
        value = recall(key)

        if value:
            print(f"JARVIS > {value}")
        else:
            print("JARVIS > I don't remember that yet, Boss.")

    elif cmd == "exit":
        print("JARVIS > Goodbye Boss.")
        break

    else:
        print("JARVIS > Unknown command.")
