GUIDELINES = [
    {"text": "Understand user needs and context of use", "book": "Dix et al.", "category": "User Research", "sdlc": "1. Requirement Analysis"},
    {"text": "Define clear user personas and task hierarchies", "book": "Cooper", "category": "Task Analysis", "sdlc": "1. Requirement Analysis"},
    {"text": "Strive for consistency in terminology and layout", "book": "Shneiderman", "category": "Consistency", "sdlc": "2. UI Design"},
    {"text": "Keep screen alignment and visual hierarchy clean", "book": "Galitz", "category": "Layout", "sdlc": "2. UI Design"},
    {"text": "Limit menu items to 7±2 chunks to reduce memory load", "book": "Miller / Dix", "category": "Cognitive Load", "sdlc": "2. UI Design"},
    {"text": "Use familiar real-world metaphors for icons", "book": "Norman", "category": "Metaphors", "sdlc": "2. UI Design"},
    {"text": "Avoid relying solely on colour to convey information", "book": "Galitz", "category": "Accessibility", "sdlc": "2. UI Design"},
    {"text": "Design dialogs to yield clear closure", "book": "Shneiderman", "category": "Dialog Design", "sdlc": "2. UI Design"},
    {"text": "Provide informative feedback for every user action", "book": "Shneiderman", "category": "Feedback", "sdlc": "3. Implementation"},
    {"text": "Enable frequent users to use keyboard shortcuts", "book": "Shneiderman", "category": "Efficiency", "sdlc": "3. Implementation"},
    {"text": "Permit easy reversal of actions (Undo/Redo)", "book": "Shneiderman", "category": "Error Recovery", "sdlc": "3. Implementation"},
    {"text": "Provide context-sensitive tooltips and online help", "book": "Dix et al.", "category": "User Support", "sdlc": "3. Implementation"},
    {"text": "Offer simple error handling and constructive messages", "book": "Shneiderman", "category": "Error Prevention", "sdlc": "4. Testing & Evaluation"},
    {"text": "Conduct heuristic evaluation with usability experts", "book": "Nielsen", "category": "Evaluation", "sdlc": "4. Testing & Evaluation"},
    {"text": "Test interface accessibility with diverse end-users", "book": "Dix et al.", "category": "Universal Design", "sdlc": "4. Testing & Evaluation"}
]

keyword = input("Search guidelines by keyword or source book (leave blank for all): ").strip().lower()
matches = [g for g in GUIDELINES if keyword in g["text"].lower() or keyword in g["book"].lower() or keyword in g["category"].lower()]

print(f"\nFound {len(matches)} Guidelines:\n" + "-" * 65)
for i, g in enumerate(matches, 1):
    print(f"{i}. [{g['sdlc']}] {g['text']}")
    print(f"   Source: {g['book']} | Category: {g['category']}\n")