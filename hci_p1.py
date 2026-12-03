import time
import os

ltm = {"capital of india":"delhi"}

# Short-Term Memory
print("STM Test: Memorize this number at 3 seconds:")
stm_numbers = "23678"
print(stm_numbers)

time.sleep(3)
os.system("cls" if os.name=="nt" else "clear")

ans_num = input("Enter the number: ")
if stm_numbers == ans_num: print("STM Pass! You memorize the number.")
else:print("STM Fail! You are not memorize the number.")

# Long-Term Memory
ans_ltm = input("Enter capital of india: ")
if ans_ltm == ltm['capital of india']:
    print("LTM Pass! You permanent memorize.")
else: print("LTM Fail! You are not permanent memorize.")