import time

print("===================================")
print("      J.A.R.V.I.S. X.T.R.E.M.E")
print("===================================")

print("\nInitializing...")
time.sleep(1)

print("Loading Core...")
time.sleep(1)

print("Loading Memory...")
time.sleep(1)

print("Loading Voice Engine...")
time.sleep(1)

print("Loading Vision System...")
time.sleep(1)

print("\nSystem Online.")
print("Yes Boss.\n")

while True:
    command = input("Boss > ").lower()

    if command == "hello":
        print("JARVIS > Hello Boss!")

    elif command == "who are you":
        print("JARVIS > I am J.A.R.V.I.S. X.T.R.E.M.E.")

    elif command == "status":
        print("JARVIS > All systems are operational.")

    elif command == "time":
        import datetime
        now = datetime.datetime.now()
        print("JARVIS >", now.strftime("%H:%M:%S"))

    elif command == "exit":
        print("JARVIS > Goodbye Boss.")
        break

    else:
        print("JARVIS > Sorry Boss, I don't understand that command yet.")
