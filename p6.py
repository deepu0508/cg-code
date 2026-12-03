HELP_TOPICS = {
    "password": "Go to Settings > Security > Reset Password and verify via OTP.",
    "network": "Check Wi-Fi connection, toggle Airplane mode, or restart your router.",
    "install": "Run 'pip install cg-code' in your terminal to install the package.",
    "shortcut": "Use Ctrl+Z for Undo, Ctrl+Y for Redo, and Ctrl+S to Save.",
    "display": "Open Display Settings to adjust screen brightness and resolution."
}

print("=== Online Help & Support System ===")
print("Available topics:", ", ".join(HELP_TOPICS.keys()))

while True:
    query = input("\nSearch help topic (or type 'exit'): ").strip().lower()
    if query == "exit":
        break
    found = [k for k in HELP_TOPICS if query in k or k in query]
    if found:
        for topic in found:
            print(f"\nTopic: {topic.upper()}\nAnswer: {HELP_TOPICS[topic]}")
    else:
        print("No help article found. Try keywords like: password, network, install, shortcut.")