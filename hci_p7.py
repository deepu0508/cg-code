
print("=== Learning System Feedback Questionnaire ===")
print("Rating: 1 (Poor) to 5 (Excellent)")

q1 = int(input("1. How to easy navigation in Hypermedia system? (1-5): "))
q2 = int(input("2. How to easy focus on Sequential System? (1-5): "))
pref = input("3. Which system how more like? (Hypermedia/Sequential): ")

print("User Evaluation Summary")
print(f"Hypermedia Score: {q1}/5")
print(f"Sequential score: {q2}/5")
print(f"Prefered System: {pref.capitalize()}")