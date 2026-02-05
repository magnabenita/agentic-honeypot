from fastapi import FastAPI, Header, HTTPException
from app.config import API_KEY
from app.models import HoneypotRequest
from app.memory import get_session
from app.detector import detect_scam
from app.agent import generate_reply
from app.extractor import extract
from app.callback import send_callback

app = FastAPI(title="Agentic Honeypot API")

@app.get("/")
def root():
    return {"message": "API is live. Use /docs for testing."}
    
@app.post("/api/honeypot")
def honeypot_endpoint(
    payload: HoneypotRequest,
    x_api_key: str = Header(None)
):
    # 🔐 API Key validation
    if x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Invalid API key")

    session = get_session(payload.sessionId)

    # Store incoming message
    session["messages"].append(payload.message.dict())

    # Scam detection
    scam_detected, keywords = detect_scam(payload.message.text)

    if scam_detected:
        session["scamDetected"] = True
        session["intelligence"]["suspiciousKeywords"].extend(keywords)

    # Intelligence extraction (only from scammer)
    if payload.message.sender == "scammer":
        extracted = extract(payload.message.text)

        for key, values in extracted.items():
            session["intelligence"][key].extend(values)

    # Agent reply
    turn_count = len(session["messages"])
    reply_text = generate_reply(turn_count)

    # 🚨 FINAL CALLBACK CONDITION
    if session["scamDetected"] and turn_count >= 6 and not session.get("callbackSent"):
        callback_payload = {
            "sessionId": payload.sessionId,
            "scamDetected": True,
            "totalMessagesExchanged": turn_count,
            "extractedIntelligence": session["intelligence"],
            "agentNotes": "Urgency-based scam with payment redirection patterns"
        }
        send_callback(callback_payload)
        session["callbackSent"] = True

    return {
        "status": "success",
        "reply": reply_text
    }
