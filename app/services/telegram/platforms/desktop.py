import os
import subprocess


class TelegramDesktop:
    """
    Opens Telegram Desktop on Windows.

    Supports:
    1. Microsoft Store Telegram
    2. Normal Telegram Desktop installation
    """

    def open(self):

        print("Searching for Telegram Desktop...")

        # ==================================================
        # Method 1: Microsoft Store / Windows App
        # ==================================================

        app_id = self._find_telegram_app()

        if app_id:

            print(
                f"Telegram Windows app found: {app_id}"
            )

            try:

                subprocess.Popen(
                    [
                        "explorer.exe",
                        f"shell:AppsFolder\\{app_id}"
                    ]
                )

                print("Telegram Desktop opened.")

                return True

            except Exception as e:

                print(
                    f"Could not open Telegram app: {e}"
                )

        # ==================================================
        # Method 2: Normal Telegram.exe
        # ==================================================

        telegram_path = self._find_telegram_exe()

        if telegram_path:

            print(
                f"Telegram executable found: "
                f"{telegram_path}"
            )

            try:

                subprocess.Popen(
                    [telegram_path]
                )

                print("Telegram Desktop opened.")

                return True

            except Exception as e:

                print(
                    f"Could not open Telegram.exe: {e}"
                )

        # ==================================================
        # Not found
        # ==================================================

        print(
            "Telegram Desktop was not found."
        )

        return False


    # ======================================================
    # Find Microsoft Store Telegram
    # ======================================================

    def _find_telegram_app(self):

        try:

            result = subprocess.run(
                [
                    "powershell",
                    "-NoProfile",
                    "-Command",
                    (
                        "Get-StartApps | "
                        "Where-Object {$_.Name -like '*Telegram*'} | "
                        "Select-Object -First 1 "
                        "-ExpandProperty AppID"
                    )
                ],
                capture_output=True,
                text=True,
                creationflags=subprocess.CREATE_NO_WINDOW
            )

            app_id = result.stdout.strip()

            if app_id:

                return app_id

        except Exception as e:

            print(
                f"Windows app search failed: {e}"
            )

        return None


    # ======================================================
    # Find Telegram.exe
    # ======================================================

    def _find_telegram_exe(self):

        possible_paths = [

            os.path.expandvars(
                r"%APPDATA%\Telegram Desktop\Telegram.exe"
            ),

            os.path.expandvars(
                r"%LOCALAPPDATA%\Telegram Desktop\Telegram.exe"
            ),

            r"C:\Program Files\Telegram Desktop\Telegram.exe",

            r"C:\Program Files (x86)\Telegram Desktop\Telegram.exe",

        ]

        for path in possible_paths:

            if os.path.exists(path):

                return path

        return None


# ==========================================================
# Global instance
# ==========================================================

telegram_desktop = TelegramDesktop()