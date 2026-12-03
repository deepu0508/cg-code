import tkinter as tk


root = tk.Tk()
root.title("VCR Remote Control")

# VCR screen display
screen = tk.Label(root,text="VCR READY",bg="black",fg="lime",font=("Arial",14,"bold"),width=22,height=2)
screen.pack(pady=10)

# Icon buttons and their actions
icons = [
    ("▶ Play", "PLAYING TAPE..."),
    ("⏸ Pause", "PAUSED"),
    ("⏹ Stop", "STOPPED"),
    ("⏪ Rewind", "REWINDING <<"),
    ("⏩ Forward", "FAST FORWARD >>")
]

# Button for each icon
for icon_text, status_msg in icons:
    tk.Button(root,text=icon_text,width=18,font=("Arial",12),
              command=lambda m=status_msg:screen.config(text=m)).pack(pady=3)

root.mainloop()