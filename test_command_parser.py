from app.engine.command_parser import command_parser


print("--------------------------------")
print("VisionVoice-AI Command Parser Test")
print("--------------------------------")


commands = [
    "send a message to Moon saying hello Moon",
    "send Telegram message to Moon saying how are you",
    "message Sara saying I will call you later",
    "send a Telegram message to NineCode Vibe: hello family",
    "open telegram",
    "hello"
]


for text in commands:

    print()
    print("VOICE/TEXT:")
    print(text)

    result = command_parser.parse(text)

    print("PARSED RESULT:")
    print(result)


print()
print("--------------------------------")
print("Test completed.")
print("--------------------------------")