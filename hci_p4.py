guidelines_db = {
    "Know thy user (Understand user needs)": "1. Requirement Analysis Phase",
    "Maintain screen consistency & layout": "2. UI Design Phase",
    "Provide informative feedback & shortcuts": "3. Implementation (Coding) Phase",
    "Prevent errors & allow easy undo": "4. Testing & Evaluation Phase"
}

book_name = input("Search name of book (e.g., Designing the user interfece): ")
print(f"Book Found: '{book_name} by Ben Shneiderman")
print("-"*56)

for guideline, sdlc_phase in guidelines_db.items():
    print(f"Guideline: {guideline}")
    print(f"SDLC Stage: {sdlc_phase}")