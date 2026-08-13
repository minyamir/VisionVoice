import time
import pyautogui


class TelegramSearchService:
    """
    Searches for and opens a Telegram chat
    in the real Telegram Desktop application.
    """

    def search(self, chat_name):

        if not chat_name:
            print("No chat name provided.")
            return False

        print(
            f"Searching Telegram for: {chat_name}"
        )

        try:

            # -----------------------------------------
            # Give Telegram time to become active
            # -----------------------------------------

            time.sleep(1)

            # -----------------------------------------
            # Open Telegram search
            #
            # Ctrl + K is Telegram Desktop's
            # global search shortcut.
            # -----------------------------------------

            pyautogui.hotkey(
                "ctrl",
                "k"
            )

            time.sleep(1)

            # -----------------------------------------
            # Clear previous search
            # -----------------------------------------

            pyautogui.hotkey(
                "ctrl",
                "a"
            )

            pyautogui.press(
                "backspace"
            )

            # -----------------------------------------
            # Type chat name
            # -----------------------------------------

            pyautogui.write(
                chat_name,
                interval=0.08
            )

            time.sleep(2)

            # -----------------------------------------
            # Select first matching result
            # -----------------------------------------

            pyautogui.press(
                "down"
            )

            time.sleep(0.5)

            pyautogui.press(
                "enter"
            )

            time.sleep(2)

            print(
                f"Telegram search completed for: "
                f"{chat_name}"
            )

            return True

        except Exception as e:

            print(
                f"Telegram search failed: {e}"
            )

            return False


# ==================================================
# Global service
# ==================================================

telegram_search = TelegramSearchService()