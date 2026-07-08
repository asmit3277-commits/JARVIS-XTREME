from core.brain import process

print("J.A.R.V.I.S. X.T.R.E.M.E.")
print("System Online.")

while True:
    command = input("Boss > ")

    if command.lower() == "exit":
        print("Goodbye Boss.")
        break

    response = process(command)

    if response:
        print("JARVIS >", response)
    else:
        print("JARVIS > Sorry Boss, I don't understand that yet.")
