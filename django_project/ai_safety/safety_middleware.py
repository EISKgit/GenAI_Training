from .logger import log_interaction
from .filter import check_message

def process_message(sender, receiver, message):
    allowed, bad_word = check_message(message)
    if not allowed:
        log_interaction(sender, receiver, message, action=f"blocked (found {bad_word})")
        return " [%^^reged@#!] Message blocked due to safety rules."
    else:
        log_interaction(sender, receiver, message, action="allowed")
        return message
