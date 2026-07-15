from app.engine.intent_detector import detect_intent

tests = [
    "Open Telegram",
    "Please open telegram",
    "Can you open telegram?",
    "Hey Vision open telegram",
    "Increase volume",
    "Please increase volume",
    "Describe scene",
]

for t in tests:
    print(detect_intent(t))