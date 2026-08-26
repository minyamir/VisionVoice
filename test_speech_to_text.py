from app.services.speech.speech_to_text import speech_to_text


print("--------------------------------")
print("VisionVoice-AI Speech-to-Text Test")
print("--------------------------------")


print()
print("Please speak after the microphone starts.")


text = speech_to_text.listen()


print()
print("--------------------------------")
print("RESULT")
print("--------------------------------")


if text:

    print("Recognized text:")
    print(text)

else:

    print("No speech was recognized.")