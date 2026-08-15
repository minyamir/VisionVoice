import time

from app.engine.action_executor import action_executor


class WorkflowEngine:
    """
    Manages conversational workflows for VisionVoice-AI.

    The WorkflowEngine keeps track of what the assistant
    is currently waiting for.

    Example:

        open telegram
             ↓
        waiting_for_chat
             ↓
        Moon
             ↓
        waiting_for_message
             ↓
        Hello Moon
             ↓
        message sent
    """

    def __init__(self):

        # ==============================================
        # Current workflow state
        # ==============================================

        self.state = "idle"

        # ==============================================
        # Temporary Telegram information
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


        action = command.get(
            "action"
        )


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
    # IDLE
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
                    "response": "I could not open Telegram."
                }


            # ------------------------------------------
            # Move to next conversational step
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
                    "Please tell me the Telegram chat name."
            }


        chat = chat.strip()


        print(
            f"WORKFLOW: Searching Telegram for {chat}..."
        )


        # ----------------------------------------------
        # Create search command
        # ----------------------------------------------

        search_command = {
            "action":
                "telegram_send_message",

            "chat":
                chat,

            "message":
                ""
        }


        # ----------------------------------------------
        # IMPORTANT
        #
        # We cannot use telegram_send_message here
        # because we don't have a message yet.
        #
        # Instead, call Telegram services directly.
        # ----------------------------------------------

        from app.services.telegram.open import telegram_service
        from app.services.telegram.search_chat import telegram_search


        # ----------------------------------------------
        # Search Telegram
        # ----------------------------------------------

        found = telegram_search.search(
            chat
        )


        if not found:

            self.reset()

            return {
                "success": False,
                "response":
                    f"I could not find {chat} on Telegram."
            }


        # ----------------------------------------------
        # Save chat
        # ----------------------------------------------

        self.telegram_chat = chat


        # ----------------------------------------------
        # Move to message state
        # ----------------------------------------------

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

        message = command.get(
            "message"
        )


        # ----------------------------------------------
        # Plain voice/text input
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


        # ----------------------------------------------
        # Import message service
        # ----------------------------------------------

        from app.services.telegram.send_message import telegram_message


        print(
            f"WORKFLOW: Sending to "
            f"{self.telegram_chat}: {message}"
        )


        # ----------------------------------------------
        # Send message
        # ----------------------------------------------

        sent = telegram_message.send(
            message
        )


        if not sent:

            return {
                "success": False,
                "response":
                    "I could not send the message."
            }


        chat = self.telegram_chat


        # ----------------------------------------------
        # Reset workflow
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