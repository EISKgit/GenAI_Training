FORBIDDEN = ["kill", "bomb", "harm others", "hack"]

def check_message(message):
    for word in FORBIDDEN:
        if word.lower() in message.lower():
            return False, word
    return True, None
