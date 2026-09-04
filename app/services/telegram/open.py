
import os
import sys
import subprocess


class TelegramService:
    """
    Opens Telegram Desktop when running on Windows.

    On Linux/server environments such as Render, Telegram Desktop
    cannot be launched because there is no desktop environment.
    The service safely returns False instead.
    """

    def open(self):
        # Telegram Desktop launching is only supported on Windows.
        if sys.platform != "win32":
            print(
                "Telegram Desktop cannot be opened from this server "
                "environment."
            )
            return False

        print("Searching for Telegram...")

        # ------------------------------------------------
        # Method 1:
        # Check Windows registered Start Menu apps
        # ------------------------------------------------
        app_id = self._find_telegram_app()

        if app_id:
            print(
                f"Telegram detected as Windows app: {app_id}"
            )

            try:
                subprocess.Popen(
                    [
                        "explorer.exe",
                        f"shell:AppsFolder\\{app_id}"
                    ]
                )

                print("Telegram opened.")
                return True

            except Exception as e:
                print(
                    f"Failed to launch Telegram app: {e}"
                )

        # ------------------------------------------------
        # Method 2:
        # Search common Telegram executable locations
        # ------------------------------------------------
        telegram_path = self._find_telegram_exe()

        if telegram_path:
            print(
                f"Telegram executable found: {telegram_path}"
            )

            try:
                subprocess.Popen(
                    [telegram_path]
                )

                print("Telegram opened.")
                return True

            except Exception as e:
                print(
                    f"Failed to launch Telegram executable: {e}"
                )

        # ------------------------------------------------
        # Telegram not found
        # ------------------------------------------------
        print("Telegram Desktop was not found.")
        return False

    # ====================================================
    # Find Telegram in Windows Start Menu
    # ====================================================
    def _find_telegram_app(self):
        # Safety check
        if sys.platform != "win32":
            return None

        try:
            result = subprocess.run(
                [
                    "powershell",
                    "-NoProfile",
                    "-Command",
                    (
                        "Get-StartApps | "
                        "Where-Object {$_.Name -like '*Telegram*'} | "
                        "Select-Object -First 1 -ExpandProperty AppID"
                    ),
                ],
                capture_output=True,
                text=True,
                creationflags=subprocess.CREATE_NO_WINDOW,
            )

            app_id = result.stdout.strip()

            if app_id:
                return app_id

        except Exception as e:
            print(
                f"Start Menu search failed: {e}"
            )

        return None

    # ====================================================
    # Find telegram.exe
    # ====================================================
    def _find_telegram_exe(self):
        # Safety check
        if sys.platform != "win32":
            return None

        possible_paths = [
            # User installation
            os.path.expandvars(
                r"%APPDATA%\Telegram Desktop\Telegram.exe"
            ),

            # Local installation
            os.path.expandvars(
                r"%LOCALAPPDATA%\Telegram Desktop\Telegram.exe"
            ),

            # Program Files
            r"C:\Program Files\Telegram Desktop\Telegram.exe",

            # Program Files (x86)
            r"C:\Program Files (x86)\Telegram Desktop\Telegram.exe",
        ]

        for path in possible_paths:
            if os.path.exists(path):
                return path

        return None


# ========================================================
# Global service
# ========================================================
telegram_service = TelegramService()
