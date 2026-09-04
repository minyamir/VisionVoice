import sys
import time


class TelegramSearchService:
    """
    Searches for and opens a Telegram chat
    in the real Telegram Desktop application.

    Windows:
        Uses PyAutoGUI to control Telegram Desktop.

    Linux / Render:
        Desktop GUI automation is not available,
        so the service safely returns False.
    """

    def search(self, chat_name):

        if not chat_name:
            print("No chat name provided.")
            return False

        # --------------------------------------------------
        # Telegram Desktop GUI automation only works
        # on a machine with a graphical desktop.
        # --------------------------------------------------

        if sys.platform != "win32":
            print(
                "Telegram Desktop chat search is not available "
                "in this server environment."
            )
            return False

        # Import PyAutoGUI only on Windows.
        # This prevents Render/Linux from importing it
        # during application startup.
        try:
            import pyautogui
        except ImportError as e:
            print(
                f"PyAutoGUI is not available on Windows: {e}"
            )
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
