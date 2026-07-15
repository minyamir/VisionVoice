import os


def open_telegram():

    try:

        os.system("start telegram:")

        return "Telegram opened."

    except Exception as e:

        return str(e)