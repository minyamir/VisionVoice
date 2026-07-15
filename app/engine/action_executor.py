"""
Action Executor

Receives an intent from the Intent Detector and
calls the correct service.
"""

from app.services.telegram.open import open_telegram
from app.services.system.volume import volume_up
from app.services.vision.scene_description import describe_scene


class ActionExecutor:

    def execute(self, intent: dict):

        if not intent:
            return {
                "success": False,
                "message": "No intent found."
            }

        category = intent.get("category")
        action = intent.get("action")

        try:

            # -------------------------
            # TELEGRAM
            # -------------------------

            if category == "telegram":

                if action == "telegram_open":

                    result = open_telegram()

                    return {
                        "success": True,
                        "service": "telegram",
                        "result": result
                    }

            # -------------------------
            # SYSTEM
            # -------------------------

            elif category == "system":

                if action == "volume_up":

                    result = volume_up()

                    return {
                        "success": True,
                        "service": "system",
                        "result": result
                    }

            # -------------------------
            # VISION
            # -------------------------

            elif category == "vision":

                if action == "describe_scene":

                    result = describe_scene()

                    return {
                        "success": True,
                        "service": "vision",
                        "result": result
                    }

            return {
                "success": False,
                "message": f"No handler for {category}:{action}"
            }

        except Exception as e:

            return {
                "success": False,
                "message": str(e)
            }


executor = ActionExecutor()