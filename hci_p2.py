import datetime

print("Hello! I am your assistant. You can ask about time, date, or greeting.")

while True:
    user_input = input("User: ").lower()
    
    if "hello" in user_input or "hi" in user_input:
        print("Assistant: Hello! how can i help you?")
    elif "time" in user_input:
        print(f"Assistant: Current time is {datetime.datetime.now().strftime("%H:%M:%S")}")
    elif "date" in user_input:
        print(f"Assistant: Today date is {datetime.datetime.today()}")
    elif "bye" in user_input:
        print("Assistant: Bye! Meet again.")
        break
    else:
        print("Assistant: i can not understand your requirement.")

