import hashlib

CREDENTIALS_FILE = "credentials.txt"
SEPARATOR = ";"


def hashPassword(password):
    return hashlib.md5(password.encode()).hexdigest()


def readUsers():
    try:
        with open(CREDENTIALS_FILE, "r", encoding="UTF-8") as file:
            return [line.strip().split(SEPARATOR) for line in file if line.strip()]
    except FileNotFoundError:
        return []


def writeUsers(users):
    with open(CREDENTIALS_FILE, "w", encoding="UTF-8") as file:
        for user in users:
            file.write(SEPARATOR.join(user) + "\n")


def register(username, password):
    users = readUsers()
    users.append([str(len(users)), username, hashPassword(password)])
    writeUsers(users)


def viewProfile(username):
    for user in readUsers():
        if user[1] == username:
            return user
    return None


def login(username, password):
    user = viewProfile(username)
    return user is not None and user[2] == hashPassword(password)


def change_password(username, password):
    users = readUsers()
    for user in users:
        if user[1] == username:
            user[2] = hashPassword(password)
    writeUsers(users)
