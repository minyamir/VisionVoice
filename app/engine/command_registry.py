"""
Stores all supported commands for the VisionVoice-AI assistant.
"""

COMMANDS = {
    "system": {
        "open calculator": "open_calculator",
        "open notepad": "open_notepad",
        "open paint": "open_paint",
        "shutdown computer": "shutdown",
        "restart computer": "restart",
        "lock computer": "lock",
        "increase volume": "volume_up",
        "decrease volume": "volume_down",
        "mute volume": "mute",
        "brightness up": "brightness_up",
        "brightness down": "brightness_down",
    },

    "browser": {
        "open chrome": "open_chrome",
        "open edge": "open_edge",
        "open firefox": "open_firefox",
        "search google": "google_search",
        "download file": "download_file",
    },

    "telegram": {
        "open telegram": "telegram_open",
        "send message": "telegram_send_message",
        "read messages": "telegram_read_messages",
        "search chat": "telegram_search_chat",
    },

    "whatsapp": {
        "open whatsapp": "whatsapp_open",
        "send message": "whatsapp_send_message",
        "read messages": "whatsapp_read_messages",
    },

    "vision": {
        "describe scene": "describe_scene",
        "detect objects": "detect_objects",
        "detect person": "detect_person",
        "detect obstacle": "detect_obstacle",
        "detect currency": "detect_currency",
        "detect color": "detect_color",
    },

    "navigation": {
        "start navigation": "start_navigation",
        "guide me": "guide_me",
        "stop navigation": "stop_navigation",
    },

    "screen": {
        "read screen": "read_screen",
        "take screenshot": "take_screenshot",
    },

    "reminder": {
        "set reminder": "set_reminder",
        "set alarm": "set_alarm",
    },

    "emergency": {
        "call emergency": "call_emergency",
        "send sos": "send_sos",
    }
}


def get_all_commands():
    return COMMANDS


def find_command(text: str):
    """
    Returns the internal action if a command exists.
    """

    text = text.lower().strip()

    for category, commands in COMMANDS.items():
        if text in commands:
            return {
                "category": category,
                "action": commands[text]
            }

    return None