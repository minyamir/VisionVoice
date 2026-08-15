import time

from app.services.telegram.open import telegram_service
from app.services.telegram.search_chat import telegram_search
from app.services.telegram.send_message import telegram_message


class ActionExecutor:
    """
    Executes commands produced by CommandParser.

    The executor is responsible for actually performing
    actions in external applications.
    """

    def execute(self, command):

        if not command:

            return False


        action = command.get("action")


        # ==================================================
        # UNKNOWN COMMAND
        # ==================================================

        if action == "unknown":

            print(
                "Unknown command:"
            )

            print(
                command.get("text", "")
            )

            return False


        # ==================================================
        # TELEGRAM SEND MESSAGE
        # ==================================================

        if action == "telegram_send_message":

            return self._telegram_send_message(
                command
            )


        # ==================================================
        # TELEGRAM OPEN
        # ==================================================

        if action == "telegram_open":

            return self._telegram_open()


        # ==================================================
        # Unsupported action
        # ==================================================

        print(
            f"Unsupported action: {action}"
        )

        return False


    # ======================================================
    # OPEN TELEGRAM
    # ======================================================

    def _telegram_open(self):

        print(
            "Opening Telegram..."
        )


        opened = telegram_service.open()


        if not opened:

            print(
                "ERROR: Telegram could not be opened."
            )

            return False


        print(
            "Telegram opened successfully."
        )


        time.sleep(4)


        return True


    # ======================================================
    # TELEGRAM SEND MESSAGE
    # ======================================================

    def _telegram_send_message(
        self,
        command
    ):

        chat = command.get(
            "chat"
        )

        message = command.get(
            "message"
        )


        if not chat:

            print(
                "ERROR: Telegram chat is missing."
            )

            return False


        if not message:

            print(
                "ERROR: Telegram message is missing."
            )

            return False


        # -----------------------------------------------
        # STEP 1 — OPEN TELEGRAM
        # -----------------------------------------------

        print(
            "1. Opening Telegram..."
        )


        opened = telegram_service.open()


        if not opened:

            print(
                "ERROR: Telegram could not be opened."
            )

            return False


        print(
            "Telegram opened successfully."
        )


        time.sleep(4)


        # -----------------------------------------------
        # STEP 2 — SEARCH CHAT
        # -----------------------------------------------

        print(
            f"2. Searching for {chat}..."
        )


        found = telegram_search.search(
            chat
        )


        if not found:

            print(
                f"ERROR: Could not open "
                f"Telegram chat: {chat}"
            )

            return False


        print(
            f"{chat} chat opened successfully."
        )


        # -----------------------------------------------
        # IMPORTANT
        # -----------------------------------------------

        # Give Telegram time to completely
        # switch from search view to chat view.

        time.sleep(3)


        # -----------------------------------------------
        # STEP 3 — SEND MESSAGE
        # -----------------------------------------------

        print(
            f"3. Sending message: {message}"
        )


        sent = telegram_message.send(
            message
        )


        if not sent:

            print(
                "ERROR: Telegram message "
                "was not sent."
            )

            return False


        print(
            f"Message successfully sent "
            f"to {chat}."
        )


        return True


# ==========================================================
# GLOBAL EXECUTOR
# ==========================================================

action_executor = ActionExecutor()