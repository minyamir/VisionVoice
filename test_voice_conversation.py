from app.services.speech.speech_to_text import speech_to_text
from app.engine.command_parser import command_parser
from app.engine.workflow_engine import workflow_engine


print("--------------------------------")
print("VisionVoice-AI Voice Assistant")
print("--------------------------------")


# ==========================================================
# RESET WORKFLOW
# ==========================================================

workflow_engine.reset()


# ==========================================================
# CONTINUOUS VOICE CONVERSATION
# ==========================================================

while True:

    print()
    print("--------------------------------")
    print("ASSISTANT")
    print("--------------------------------")

    print("Listening...")


    # ======================================================
    # LISTEN TO USER
    # ======================================================

    voice_text = speech_to_text.listen()


    if not voice_text:

        print()
        print("I did not hear anything.")

        continue


    # ======================================================
    # CLEAN TEXT
    # ======================================================

    voice_text = voice_text.strip()


    # ======================================================
    # EXIT
    # ======================================================

    if voice_text.lower() in [
        "exit",
        "quit",
        "stop",
        "goodbye"
    ]:

        print()
        print("ASSISTANT:")
        print("Goodbye.")

        break


    # ======================================================
    # DISPLAY WHAT USER SAID
    # ======================================================

    print()
    print("YOU SAID:")
    print(voice_text)


    # ======================================================
    # PARSE VOICE COMMAND
    # ======================================================

    command = command_parser.parse(
        voice_text
    )


    print()
    print("PARSED COMMAND:")
    print(command)


    # ======================================================
    # EXECUTE WORKFLOW
    # ======================================================

    print()
    print("WORKFLOW EXECUTING...")


    result = workflow_engine.process(
        command
    )


    # ======================================================
    # WORKFLOW RESULT
    # ======================================================

    print()
    print("WORKFLOW RESULT:")
    print(result)


    # ======================================================
    # ASSISTANT RESPONSE
    # ======================================================

    response = result.get(
        "response",
        "I could not complete that action."
    )


    print()
    print("ASSISTANT:")
    print(response)


    # ======================================================
    # CONTINUE LISTENING
    # ======================================================

    if not result.get("success"):

        print()
        print("The workflow was not completed.")

        # Keep listening
        continue