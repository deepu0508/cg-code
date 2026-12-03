import tkinter as tk
from tkinter import filedialog, simpledialog, messagebox

# ==========================================================
# VERSION A: DIRECT MANIPULATION INTERFACE (GUI + Toolbar)
# ==========================================================
def run_version_a():
    root = tk.Tk()
    root.title("Version A: Direct Manipulation Word Processor")
    root.geometry("650x450")

    toolbar = tk.Frame(root, bg="#e0e0e0", pady=5)
    toolbar.pack(fill=tk.X)

    text = tk.Text(root, undo=True, font=("Arial", 12), wrap=tk.WORD)
    text.pack(expand=True, fill=tk.BOTH, padx=10, pady=10)

    def save_file():
        path = filedialog.asksaveasfilename(defaultextension=".txt")
        if path:
            with open(path, "w") as f:
                f.write(text.get("1.0", tk.END))

    def make_bold():
        try:
            text.tag_add("bold", "sel.first", "sel.last")
            text.tag_config("bold", font=("Arial", 12, "bold"))
        except tk.TclError:
            messagebox.showinfo("Tip", "Select text directly with mouse first!")

    tk.Button(toolbar, text="Bold Selection", command=make_bold).pack(side=tk.LEFT, padx=5)
    tk.Button(toolbar, text="Undo", command=text.edit_undo).pack(side=tk.LEFT, padx=5)
    tk.Button(toolbar, text="Redo", command=text.edit_redo).pack(side=tk.LEFT, padx=5)
    tk.Button(toolbar, text="Save", command=save_file).pack(side=tk.LEFT, padx=5)
    tk.Button(toolbar, text="Clear", command=lambda: text.delete("1.0", tk.END)).pack(side=tk.RIGHT, padx=5)

    root.mainloop()

# ==========================================================
# VERSION B: NON-DIRECT MANIPULATION (Command/Dialog Driven)
# ==========================================================
def run_version_b():
    doc_lines = []
    print("\n=== Version B: Command-Driven Word Processor ===")
    print("Commands: ADD, DELETE <line_no>, REPLACE <line_no>, VIEW, EXIT")
    while True:
        cmd = input("\nCommand> ").strip()
        parts = cmd.split(" ", 1)
        action = parts[0].upper()

        if action == "ADD":
            doc_lines.append(input("Enter text line: "))
        elif action == "DELETE" and len(parts) > 1:
            idx = int(parts[1]) - 1
            if 0 <= idx < len(doc_lines):
                doc_lines.pop(idx)
        elif action == "REPLACE" and len(parts) > 1:
            idx = int(parts[1]) - 1
            if 0 <= idx < len(doc_lines):
                doc_lines[idx] = input("New text: ")
        elif action == "VIEW":
            for i, line in enumerate(doc_lines, 1):
                print(f"{i}: {line}")
        elif action == "EXIT":
            break
        else:
            print("Invalid command syntax.")

# Choose version to run:
choice = input("Run Version A (Direct Manipulation) or Version B (Command-Driven)? [A/B]: ").strip().upper()
if choice == "A":
    run_version_a()
else:
    run_version_b()