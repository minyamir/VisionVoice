from app.services.telegram.open import telegram_service


print("Testing Telegram...")

success = telegram_service.open()


if success:

    print("Telegram opened successfully.")

else:

    print("Could not open Telegram.")