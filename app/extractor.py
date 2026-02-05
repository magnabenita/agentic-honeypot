import re

UPI_REGEX = r"[a-zA-Z0-9.\-_]{2,}@[a-zA-Z]{2,}"
URL_REGEX = r"https?://\S+"
PHONE_REGEX = r"\+91\d{10}"
ACCOUNT_REGEX = r"\b\d{9,18}\b"

def extract(text: str):
    return {
        "upiIds": re.findall(UPI_REGEX, text),
        "phishingLinks": re.findall(URL_REGEX, text),
        "phoneNumbers": re.findall(PHONE_REGEX, text),
        "bankAccounts": re.findall(ACCOUNT_REGEX, text)
    }