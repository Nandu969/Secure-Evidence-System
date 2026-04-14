import hashlib
import json
import os

USER_FILE = "storage/users.json"

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def register(username, password):
    users = {}

    if os.path.exists(USER_FILE):
        with open(USER_FILE, "r") as f:
            users = json.load(f)

    users[username] = hash_password(password)

    with open(USER_FILE, "w") as f:
        json.dump(users, f)

def login(username, password):
    if not os.path.exists(USER_FILE):
        return False

    with open(USER_FILE, "r") as f:
        users = json.load(f)

    return users.get(username) == hash_password(password)