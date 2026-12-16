import loginLib


def userMenu(username):
    while True:
        print("User menu:")
        print("1 - View profile")
        print("2 - Change password")
        print("0 - Logout")
        choice = input("Your choice: ")

        if choice == "1":
            profile = loginLib.viewProfile(username)
            print(f"Profile ID {profile[0]} - {profile[1]}")
        elif choice == "2":
            loginLib.change_password(username, input("Insert new password: "))
            print("Password changed!")
        elif choice == "0":
            print("Logging out...")
            return
        else:
            print("Unknown option!")
        print()


def main():
    print("Program starting.")

    while True:
        print("Options:")
        print("1 - Login")
        print("2 - Register")
        print("0 - Exit")
        choice = input("Your choice: ")

        if choice == "1":
            username = input("Insert username: ")
            if loginLib.login(username, input("Insert password: ")):
                print("Authentication successful!")
                print()
                userMenu(username)
            else:
                print("Authentication failed!")
        elif choice == "2":
            username = input("Insert username: ")
            loginLib.register(username, input("Insert password: "))
            print("User registration completed!")
        elif choice == "0":
            print("Exiting program.")
            break
        else:
            print("Unknown option!")
        print()

    print("\nProgram ending.")


if __name__ == "__main__":
    main()
