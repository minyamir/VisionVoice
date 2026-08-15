import time

from app.services.telegram.open import telegram_service
from app.services.telegram.search_chat import telegram_search
from app.services.telegram.send_message import telegram_message


print("--------------------------------")
print("Telegram REAL Message Workflow")
print("--------------------------------")


# ============================================================
# STEP 1 — OPEN TELEGRAM
# ============================================================

print("1. Opening Telegram...")

opened = telegram_service.open()

if not opened:

    print("ERROR: Telegram could not be opened.")

    exit()


print("Telegram opened successfully.")

# Give Telegram time to appear
time.sleep(4)


# ============================================================
# STEP 2 — SEARCH FOR NINECODE VIBE
# ============================================================

print("2. Searching for NineCode Vibe...")

found = telegram_search.search("NineCode Vibe")

if not found:

    print("ERROR: NineCode Vibe chat could not be opened.")

    exit()


print("NineCode Vibe chat opened successfully.")

# IMPORTANT:
# Give Telegram time to switch from search
# to the actual Moon conversation.
time.sleep(3)


# ============================================================
# STEP 3 — SEND MESSAGE
# ============================================================

message = "Hi my family! This is a test message from the Telegram automation script.";

print(
    f"3. Sending message: {message}"
)

sent = telegram_message.send(
    message
)


# ============================================================
# RESULT
# ============================================================

print("--------------------------------")

if sent:

    print("SUCCESS!")
    print("Telegram opened.")
    print("NineCode Vibe chat opened.")
    print(f"Message '{message}' sent.")

else:

    print("ERROR!")
    print("Message was not sent.")

print("--------------------------------")