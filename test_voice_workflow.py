from app.services.speech.speech_to_text import speech_to_text
from app.engine.command_parser import command_parser
from app.engine.workflow_engine import workflow_engine


print("--------------------------------")
print("VisionVoice-AI Voice Workflow Test")
print("--------------------------------")


# ==========================================================
# STEP 1 — LISTEN
# ==========================================================

print()
print("ASSISTANT:")
print("What would you like me to do?")


voice_text = speech_to_text.listen()


if not voice_text:

    print()
    print("No speech recognized.")
    exit()


# ==========================================================
# STEP 2 — PARSE
# ==========================================================

print()
print("VOICE TEXT:")
print(voice_text)


command = command_parser.parse(
    voice_text
)


print()
print("PARSED COMMAND:")
print(command)


# ==========================================================
# STEP 3 — WORKFLOW
# ==========================================================

print()
print("WORKFLOW EXECUTING...")


result = workflow_engine.process(
    command
)


print()
print("WORKFLOW RESULT:")
print(result)


# ==========================================================
# STEP 4 — ASSISTANT RESPONSE
# ==========================================================

print()
print("ASSISTANT:")

print(
    result.get("response")
)