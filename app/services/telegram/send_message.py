import sys
import time


class TelegramMessageService:
    """
    Sends a message to the currently opened Telegram chat.

    Windows:
        Uses PyAutoGUI to control Telegram Desktop.

    Linux / Render:
        Telegram Desktop GUI automation is unavailable,
        so the service safely returns False.
    """

    def send(self, message):

        if not message:
            print("No message provided.")
            return False

        # --------------------------------------------------
        # Telegram Desktop GUI automation is only supported
        # on Windows with a graphical desktop.
        # --------------------------------------------------

        if sys.platform != "win32":
            print(
                "Telegram Desktop messaging is not available "
                "in this server environment."
            )
            return False

        # Import PyAutoGUI only on Windows.
        # This prevents Render/Linux from requiring it.
        try:
            import pyautogui
        except ImportError as e:
            print(
                f"PyAutoGUI is not available: {e}"
            )
            return False

        print(
            f"Sending Telegram message: {message}"
        )

        try:

            # ==================================================
            # Get actual screen size
            # ==================================================

            screen_width, screen_height = (
                pyautogui.size()
            )

            print(
                f"Screen size: "
                f"{screen_width}x{screen_height}"
            )

            # ==================================================
            # Telegram message input
            #
            # Based on the Telegram Desktop layout:
            #
            # X ≈ 65.5% of screen width
            # Y ≈ 91.2% of screen height
            # ==================================================

            input_x = int(
                screen_width * 0.655
            )

            input_y = int(
                screen_height * 0.912
            )

            print(
                f"Clicking message input: "
                f"{input_x}, {input_y}"
            )

            # ==================================================
            # Click Telegram message box
            # ==================================================

            pyautogui.click(
                input_x,
                input_y
            )

            time.sleep(0.7)

            # ==================================================
            # Type message
            # ==================================================

            print(
                "Typing message..."
            )

            pyautogui.write(
                message,
                interval=0.06
            )

            time.sleep(0.5)

            # ==================================================
            # Send message
            # ==================================================

            print(
                "Pressing Enter..."
            )

            pyautogui.press(
                "enter"
            )

            time.sleep(1)

            print(
                "Telegram message action completed."
            )

            return True

        except Exception as e:

            print(
                f"Telegram message failed: {e}"
            )

            return False


# ==================================================
# Global service
# ==================================================

telegram_message = TelegramMessageService()
