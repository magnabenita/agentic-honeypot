SCAM_KEYWORDS = [
    "urgent", "blocked", "verify", "suspend",
    "upi", "account", "refund", "lottery", "kyc"
]

def detect_scam(text: str):
    hits = [kw for kw in SCAM_KEYWORDS if kw in text.lower()]
    return len(hits) > 0, hits