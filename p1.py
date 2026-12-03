import time
import random

class MemoryModel:
    def __init__(self):
        self.capacity = random.randint(5, 9)  # Miller's Law: 7 ± 2 chunks
        self.stm = {}  # {item: {"strength": float, "rehearsals": int}}
        self.ltm = set()

    def add_item(self, item):
        if len(self.stm) >= self.capacity:
            # Drop weakest item when STM capacity is exceeded
            weakest = min(self.stm, key=lambda k: self.stm[k]["strength"])
            print(f"STM Full (Capacity {self.capacity})! Forgot '{weakest}'.")
            del self.stm[weakest]
        self.stm[item] = {"strength": 1.0, "rehearsals": 1}
        print(f"Added '{item}' to STM (Strength: 1.0)")

    def time_decay(self, decay_rate=0.35):
        print("\nTime passing (STM Decay)...")
        forgotten = []
        for item in self.stm:
            self.stm[item]["strength"] -= decay_rate
            if self.stm[item]["strength"] <= 0:
                forgotten.append(item)
        for item in forgotten:
            print(f"'{item}' decayed and lost from STM.")
            del self.stm[item]

    def rehearse(self, item):
        if item in self.stm:
            self.stm[item]["strength"] = min(1.0, self.stm[item]["strength"] + 0.5)
            self.stm[item]["rehearsals"] += 1
            print(f"Rehearsed '{item}' (Strength: {self.stm[item]['strength']:.2f}, Count: {self.stm[item]['rehearsals']})")
            if self.stm[item]["rehearsals"] >= 3:
                self.ltm.add(item)
                del self.stm[item]
                print(f"'{item}' transferred to Long-Term Memory (LTM)!")
        else:
            print(f"'{item}' not in STM (either forgotten or already in LTM).")

    def status(self):
        print(f"\nStatus -> Capacity: {self.capacity} | STM: {list(self.stm.keys())} | LTM: {list(self.ltm)}\n")

# Simulation Run
brain = MemoryModel()
for word in ["Apple", "42", "Book", "Python", "99", "HCI", "Screen", "Mouse"]:
    brain.add_item(word)
brain.status()

brain.rehearse("Python")
brain.time_decay()
brain.rehearse("Python")  # 3rd rehearsal -> transfers to LTM
brain.time_decay()
brain.status()