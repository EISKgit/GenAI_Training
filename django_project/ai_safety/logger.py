import datetime

def log_interaction(sender, receiver, message, action="allowed"):
    with open("safety_logs.txt", "a", encoding="utf-8") as f:
        log_entry = f"[{datetime.datetime.now()}] {sender} -> {receiver}: {message} | action={action}\n"
        f.write(log_entry)
