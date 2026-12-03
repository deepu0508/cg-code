import time

# Condition 1: Without Colour Coding (Monochrome Text)
plain_tasks = [
    ("Find status CRITICAL: [1] INFO  [2] WARN  [3] CRITICAL  [4] DEBUG", "3"),
    ("Find status ERROR:    [1] OK    [2] ERROR [3] PASS      [4] WAIT", "2"),
    ("Find status ALERT:    [1] SAFE  [2] IDLE  [3] READY     [4] ALERT", "4"),
]

# Condition 2: With Colour Coding (ANSI Red highlights critical target)
RED, RESET = "\033[91m", "\033[0m"
color_tasks = [
    (f"Find status CRITICAL: [1] INFO  [2] {RED}CRITICAL{RESET}  [3] WARN      [4] DEBUG", "2"),
    (f"Find status ERROR:    [1] OK    [2] PASS      [3] READY     [4] {RED}ERROR{RESET}", "4"),
    (f"Find status ALERT:    [1] {RED}ALERT{RESET} [2] SAFE      [3] IDLE      [4] WAIT", "1"),
]

def run_trial(tasks, label):
    print(f"\n=== {label} ===")
    correct = 0
    start = time.time()
    for prompt, ans in tasks:
        print(prompt)
        user_ans = input("Enter option number (1-4): ").strip()
        if user_ans == ans:
            correct += 1
    elapsed = time.time() - start
    accuracy = (correct / len(tasks)) * 100
    return accuracy, elapsed

acc_no_color, time_no_color = run_trial(plain_tasks, "Condition 1: Without Colour Coding")
acc_color, time_color = run_trial(color_tasks, "Condition 2: With Colour Coding")

print("\n" + "=" * 45)
print("EXPERIMENT RESULTS SUMMARY")
print("=" * 45)
print(f"Without Colour -> Accuracy: {acc_no_color:.1f}% | Time: {time_no_color:.2f}s")
print(f"With Colour    -> Accuracy: {acc_color:.1f}% | Time: {time_color:.2f}s")