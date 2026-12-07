import hashlib

FILENAME = "credentials.txt"


def hash_password(password):
    return hashlib.md5(password.encode()).hexdigest()


def register():
    username = input("Insert username: ")
    password = input("Insert password: ")

    hashed_password = hash_password(password)

    with open(FILENAME, "a") as file:
        file.write(f"0;{username};{hashed_password}\n")

    print("User registration completed!")


def login():
    username = input("Insert username: ")
    password = input("Insert password: ")

    hashed_password = hash_password(password)

    try:
        with open(FILENAME, "r") as file:
            for line in file:
                parts = line.strip().split(";")

                if parts[1] == username and parts[2] == hashed_password:
                    print("Login successful!")

                    while True:
                        print("\nUser options:")
                        print("1 - View profile")
                        print("2 - Change password")
                        print("0 - Logout")

                        choice = input("Your choice: ")

                        if choice == "1":
                            print(f"Username: {username}")

                        elif choice == "2":
                            print("Change password not implemented.")

                        elif choice == "0":
                            print("Logged out.")
                            return

                    return

        print("Invalid username or password.")

    except FileNotFoundError:
        print("No users registered.")


print("Program starting.")

while True:
    print("\nOptions:")
    print("1 - Login")
    print("2 - Register")
    print("0 - Exit")

    choice = input("Your choice: ")

    if choice == "1":
        login()

    elif choice == "2":
        register()

    elif choice == "0":
        print("Exiting program.")
        break

    else:
        print("Invalid choice.")

print("\nProgram ending.")