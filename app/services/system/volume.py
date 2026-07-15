import pyautogui


def volume_up():

    for _ in range(5):
        pyautogui.press("volumeup")

    return "Volume increased."