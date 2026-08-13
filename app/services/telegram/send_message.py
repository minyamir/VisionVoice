import time
import pyautogui


class TelegramMessageService:
    """
    Sends a message to the currently opened Telegram chat.

    Telegram is already opened and the target chat is already
    selected by the previous workflow.
    """

    def send(self, message):

        if not message:

            print("No message provided.")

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
            # Based on the actual Telegram screenshot:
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