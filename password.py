pwd=input("What is the master password? ")

def view():
    pass

def add():
    pass

while True:
    mode=input("Would you like to add nwe password or view existing ones (vies/add). Press Q to quit ? ").lower()
    if mode == "q":
        break
    elif mode == "view":
        pass
    elif mode =="add":
        pass
    else:
        print("Invalid Mode.")
        continue