from app.engine.command_parser import command_parser
from app.engine.action_executor import action_executor


print("--------------------------------")
print("VisionVoice-AI Telegram Command")
print("--------------------------------")


# ==========================================================
# Simulated speech-to-text result  , test the Telegram command parsing and execution ,
#voice_text = (
#    "send a message to Moon "  ), not voice capture, but a simulated text input for testing the Telegram command parsing and execution 
# ==========================================================

voice_text = (
    "send a message to Moon "
    "saying hello Moon how are you"
)


print()
print("VOICE:")
print(voice_text)


# ==========================================================
# STEP 1 — PARSE
# ==========================================================

command = command_parser.parse(
    voice_text
)


print()
print("PARSED COMMAND:")
print(command)


# ==========================================================
# STEP 2 — EXECUTE
# ==========================================================

print()
print("EXECUTING...")


result = action_executor.execute(
    command
)


# ==========================================================
# RESULT
# ==========================================================

print()
print("--------------------------------")


if result:

    print("SUCCESS!")
    print("Telegram workflow completed.")

else:

    print("FAILED!")
    print("Telegram workflow failed.")


print("--------------------------------")