def generate_reply(turn_count: int):
    replies = [
        "Why is my account being blocked?",
        "Can you explain the issue?",
        "Please send the official link.",
        "I already completed KYC earlier."
    ]
    return replies[min(turn_count, len(replies)-1)]