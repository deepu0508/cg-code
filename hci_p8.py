
help_desk = {
    "1":"Password Reset: Goto Login page, click 'Forgot Password' and enter new password with OTP",
    "2":"Slow System: Cache clear from broswer and close extra tabs",
    "3":"Payment Issue: If money debit from your account wait, refund within 24 hours"
}

while True:
    print("Online Support System")
    print("1. Password not remember.")
    print("2. System slow.")
    print("3. Payment failed")
    
    choice = input("Choice problem number: ")
    
    if choice == "4":
        print("Closing Support System, Thank you!")
        break
    elif choice in help_desk:
        print(f"Solution: {help_desk[choice]}")
    else:
        print("Wrong option selected")