import time

from app.engine.action_executor import action_executor


class WorkflowEngine:
    """
    Manages conversational workflows for VisionVoice-AI.

    Telegram conversation:

        open telegram
             ↓
        waiting_for_telegram_chat
             ↓
        Search Moon
             ↓
        Moon chat opened
             ↓
        waiting_for_telegram_message
             ↓
        Hello Moon
             ↓
        message sent
             ↓
        idle
    """

    def __init__(self):

        # ==============================================
        # Current workflow state
        # ==============================================

        self.state = "idle"

        # ==============================================
        # Current Telegram chat
        # ==============================================

        self.telegram_chat = None


    # ==================================================
    # PROCESS USER COMMAND
    # ==================================================

    def process(self, command):

        if not command:

            return {
                "success": False,
                "response": "I did not understand that."
            }


        # ==================================================
        # IDLE STATE
        # ==================================================

        if self.state == "idle":

            return self._process_idle(
                command
            )


        # ==================================================
        # WAITING FOR TELEGRAM CHAT
        # ==================================================

        if self.state == "waiting_for_telegram_chat":

            return self._process_telegram_chat(
                command
            )


        # ==================================================
        # WAITING FOR TELEGRAM MESSAGE
        # ==================================================

        if self.state == "waiting_for_telegram_message":

            return self._process_telegram_message(
                command
            )


        # ==================================================
        # UNKNOWN STATE
        # ==================================================

        self.reset()

        return {
            "success": False,
            "response": "The workflow was reset."
        }


    # ==================================================
    # IDLE STATE
    # ==================================================

    def _process_idle(self, command):

        action = command.get(
            "action"
        )


        # ----------------------------------------------
        # OPEN TELEGRAM
        # ----------------------------------------------

        if action == "telegram_open":

            print(
                "WORKFLOW: Opening Telegram..."
            )


            success = action_executor.execute(
                command
            )


            if not success:

                return {
                    "success": False,
                    "response":
                        "I could not open Telegram."
                }


            # ------------------------------------------
            # Telegram opened
            # ------------------------------------------

            self.state = (
                "waiting_for_telegram_chat"
            )


            return {
                "success": True,
                "response":
                    "Telegram is open. "
                    "Who should I message?"
            }


        # ----------------------------------------------
        # COMPLETE TELEGRAM MESSAGE COMMAND
        #
        # Example:
        #
        # send a message to Moon saying hello
        # ----------------------------------------------

        if action == "telegram_send_message":

            success = action_executor.execute(
                command
            )


            if not success:

                return {
                    "success": False,
                    "response":
                        "I could not send the Telegram message."
                }


            return {
                "success": True,
                "response":
                    f"Message sent to "
                    f"{command.get('chat')}."
            }


        # ----------------------------------------------
        # UNKNOWN
        # ----------------------------------------------

        return {
            "success": False,
            "response":
                "I don't know how to perform that command."
        }


    # ==================================================
    # WAITING FOR TELEGRAM CHAT
    # ==================================================

    def _process_telegram_chat(
        self,
        command
    ):

        # ----------------------------------------------
        # Get chat name
        # ----------------------------------------------

        chat = command.get(
            "chat"
        )


        # ----------------------------------------------
        # If parser gave plain text
        # ----------------------------------------------

        if not chat:

            chat = command.get(
                "text"
            )


        if not chat:

            return {
                "success": False,
                "response":
                    "Please tell me the Telegram "
                    "chat or channel name."
            }


        chat = chat.strip()


        # ==================================================
        # NATURAL VOICE SEARCH COMMANDS
        # ==================================================

        prefixes = [
            "search ",
            "find ",
            "open ",
            "go to ",
            "message "
        ]


        chat_lower = chat.lower()


        for prefix in prefixes:

            if chat_lower.startswith(prefix):

                chat = chat[
                    len(prefix):
                ].strip()

                break


        # ----------------------------------------------
        # Make sure a name remains
        # ----------------------------------------------

        if not chat:

            return {
                "success": False,
                "response":
                    "Please tell me the Telegram "
                    "chat or channel name."
            }


        # ==================================================
        # SEARCH TELEGRAM
        # ==================================================

        print(
            f"WORKFLOW: Searching Telegram for {chat}..."
        )


        # ----------------------------------------------
        # Import Telegram search service
        # ----------------------------------------------

        from app.services.telegram.search_chat import (
            telegram_search
        )


        # ----------------------------------------------
        # Search
        # ----------------------------------------------

        found = telegram_search.search(
            chat
        )


        # ----------------------------------------------
        # Chat not found
        # ----------------------------------------------

        if not found:

            self.reset()

            return {
                "success": False,
                "response":
                    f"I could not find {chat} on Telegram."
            }


        # ==================================================
        # SAVE CURRENT CHAT
        # ==================================================

        self.telegram_chat = chat


        # ==================================================
        # MOVE TO MESSAGE STATE
        # ==================================================

        self.state = (
            "waiting_for_telegram_message"
        )


        time.sleep(2)


        return {
            "success": True,
            "response":
                f"{chat} chat is open. "
                "What would you like to send?"
        }


    # ==================================================
    # WAITING FOR TELEGRAM MESSAGE
    # ==================================================

    def _process_telegram_message(
        self,
        command
    ):

        # ----------------------------------------------
        # Get message
        # ----------------------------------------------

        message = command.get(
            "message"
        )


        # ----------------------------------------------
        # Plain voice input
        # ----------------------------------------------

        if not message:

            message = command.get(
                "text"
            )


        if not message:

            return {
                "success": False,
                "response":
                    "Please tell me what you want to send."
            }


        message = message.strip()


        if not message:

            return {
                "success": False,
                "response":
                    "Please tell me what you want to send."
            }


        # ==================================================
        # SEND TELEGRAM MESSAGE
        # ==================================================

        from app.services.telegram.send_message import (
            telegram_message
        )


        print(
            f"WORKFLOW: Sending to "
            f"{self.telegram_chat}: {message}"
        )


        sent = telegram_message.send(
            message
        )


        # ----------------------------------------------
        # Sending failed
        # ----------------------------------------------

        if not sent:

            return {
                "success": False,
                "response":
                    "I could not send the message."
            }


        # ----------------------------------------------
        # Save chat before reset
        # ----------------------------------------------

        chat = self.telegram_chat


        # ----------------------------------------------
        # Conversation completed
        # ----------------------------------------------

        self.reset()


        return {
            "success": True,
            "response":
                f"Message sent to {chat}."
        }


    # ==================================================
    # RESET
    # ==================================================

    def reset(self):

        self.state = "idle"

        self.telegram_chat = None


# ======================================================
# GLOBAL WORKFLOW ENGINE
# ======================================================

workflow_engine = WorkflowEngine()