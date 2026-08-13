import time

from app.services.telegram.open import  telegram_service
from app.services.telegram.search_chat import telegram_search


print("--------------------------------")
print("Testing Telegram Chat Workflow")
print("--------------------------------")


# ==========================================
# STEP 1 — Open Telegram
# ==========================================

print("1. Opening Telegram...")

opened = telegram_service.open()

if not opened:

    print("Telegram could not be opened.")

    exit()


print("Telegram opened successfully.")


# Give Telegram time to appear
time.sleep(3)


# ==========================================
# STEP 2 — Search for Moon
# ==========================================

print("2. Searching for Moon...")

result = telegram_search.search(
    "Moon"
)


# ==========================================
# STEP 3 — Result
# ==========================================

if result:

    print("--------------------------------")
    print("Moon chat opened successfully.")
    print("--------------------------------")

else:

    print("--------------------------------")
    print("Moon chat search failed.")
    print("--------------------------------")