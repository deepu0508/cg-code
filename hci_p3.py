import tkinter as tk

root = tk.Tk()
root.title("Direct Manipulate Word Processor")

text_area = tk.Text(root,height=12,width=45,undo=True,font=("Arial",12))
text_area.pack(pady=10)

tk.Button(root,text="Undo (Reverse Action)",command=text_area.edit_undo).pack(side=tk.LEFT,padx=20)
tk.Button(root,text="Clear All",command=lambda: text_area.delete("1.0",tk.END)).pack(side=tk.RIGHT,padx=20)
tk.Button(root,text="Redo",command=text_area.edit_redo).pack(side=tk.LEFT,padx=20)

root.mainloop() # Window continuosly open on screen