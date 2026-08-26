import re


class CommandParser:
    """
    Parses natural-language commands for VisionVoice-AI.

    Currently supports Telegram commands such as:

        open telegram

        start telegram

        launch telegram

        send a message to Moon saying hi

        send Telegram message to NineCode Vibe saying hello

        message Sara saying I will call you later

        send a Telegram message to Moon: hello
    """

    def parse(self, text):

        if not text:

            return {
                "action": "unknown"
            }

        # ==================================================
        # Clean input
        # ==================================================

        text = text.strip()

        # ==================================================
        # TELEGRAM
        # ==================================================

        telegram_result = self._parse_telegram(text)

        if telegram_result:

            return telegram_result

        # ==================================================
        # UNKNOWN COMMAND
        # ==================================================

        return {
            "action": "unknown",
            "text": text
        }

    # ======================================================
    # TELEGRAM PARSER
    # ======================================================

    def _parse_telegram(self, text):

        # --------------------------------------------------
        # OPEN TELEGRAM
        #
        # Examples:
        #
        # open telegram
        # start telegram
        # launch telegram
        # --------------------------------------------------

        if re.match(
            r"^(open|start|launch)\s+telegram$",
            text,
            re.IGNORECASE
        ):

            return {
                "action": "telegram_open"
            }

        # --------------------------------------------------
        # Pattern:
        #
        # send a message to Moon saying hello
        #
        # send Telegram message to Moon saying hello
        #
        # message Sara saying I will call you later
        # --------------------------------------------------

        pattern = re.compile(
            r"^(?:"
            r"send\s+(?:a\s+)?(?:telegram\s+)?message"
            r"|message"
            r")"
            r"\s+to\s+"
            r"(.+?)"
            r"\s+"
            r"(?:saying|that\s+says?)"
            r"\s+"
            r"(.+)$",
            re.IGNORECASE
        )

        match = pattern.match(text)

        if match:

            chat_name = match.group(1).strip()

            message = match.group(2).strip()

            return {
                "action": "telegram_send_message",
                "chat": chat_name,
                "message": message
            }

        # --------------------------------------------------
        # Pattern:
        #
        # send Telegram message to Moon: hello
        #
        # send a message to Moon: hello
        # --------------------------------------------------

        pattern_colon = re.compile(
            r"^send\s+(?:a\s+)?"
            r"(?:telegram\s+)?message"
            r"\s+to\s+"
            r"(.+?)"
            r"\s*:\s*"
            r"(.+)$",
            re.IGNORECASE
        )

        match = pattern_colon.match(text)

        if match:

            chat_name = match.group(1).strip()

            message = match.group(2).strip()

            return {
                "action": "telegram_send_message",
                "chat": chat_name,
                "message": message
            }

        return None


# ==========================================================
# Global parser
# ==========================================================

command_parser = CommandParser()