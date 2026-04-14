import datetime

LOG_FILE = "storage/logs.txt"

def write_log(message):
    with open(LOG_FILE, "a") as f:
        f.write(f"{datetime.datetime.now()} - {message}\n")