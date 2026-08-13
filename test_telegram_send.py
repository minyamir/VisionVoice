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
# STEP 2 — SEARCH FOR MOON
# ============================================================

print("2. Searching for Moon...")

found = telegram_search.search("Moon")

if not found:

    print("ERROR: Moon chat could not be opened.")

    exit()


print("Moon chat opened successfully.")

# IMPORTANT:
# Give Telegram time to switch from search
# to the actual Moon conversation.
time.sleep(3)


# ============================================================
# STEP 3 — SEND MESSAGE
# ============================================================

message = "ene eferalehu ";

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
    print("Moon chat opened.")
    print(f"Message '{message}' sent.")

else:

    print("ERROR!")
    print("Message was not sent.")

print("--------------------------------")