from app.engine.command_parser import command_parser
from app.engine.workflow_engine import workflow_engine


print("--------------------------------")
print("VisionVoice-AI Workflow Engine Test")
print("--------------------------------")


# ==========================================================
# STEP 1 — OPEN TELEGRAM
# ==========================================================

voice_text = "open telegram"

print()
print("VOICE:")
print(voice_text)


command = command_parser.parse(
    voice_text
)


print()
print("PARSED COMMAND:")
print(command)


print()
print("WORKFLOW EXECUTING...")


result = workflow_engine.process(
    command
)


print()
print("WORKFLOW RESULT:")
print(result)


if not result.get("success"):

    print()
    print("FAILED!")
    print("Could not open Telegram.")

    exit()


print()
print("ASSISTANT:")
print(
    result.get("response")
)


# ==========================================================
# STEP 2 — USER PROVIDES CHAT NAME
# ==========================================================

voice_text = "Moon"


print()
print("VOICE:")
print(voice_text)


command = command_parser.parse(
    voice_text
)


print()
print("PARSED COMMAND:")
print(command)


print()
print("WORKFLOW EXECUTING...")


result = workflow_engine.process(
    command
)


print()
print("WORKFLOW RESULT:")
print(result)


if not result.get("success"):

    print()
    print("FAILED!")
    print("Could not open Moon chat.")

    exit()


print()
print("ASSISTANT:")
print(
    result.get("response")
)


# ==========================================================
# STEP 3 — USER PROVIDES MESSAGE
# ==========================================================

voice_text = "Hello Moon, how are you?"


print()
print("VOICE:")
print(voice_text)


command = command_parser.parse(
    voice_text
)


print()
print("PARSED COMMAND:")
print(command)


print()
print("WORKFLOW EXECUTING...")


result = workflow_engine.process(
    command
)


print()
print("WORKFLOW RESULT:")
print(result)


if result.get("success"):

    print()
    print("--------------------------------")
    print("SUCCESS!")
    print("Complete Telegram conversational workflow finished.")
    print("--------------------------------")

else:

    print()
    print("--------------------------------")
    print("FAILED!")
    print("Telegram workflow failed.")
    print("--------------------------------")