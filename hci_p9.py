import tkinter as tk 


root = tk.Tk()
root.title("Drawing Board")


# Drawing Board Using Canvas
canvas = tk.Canvas(root,width=350,height=220,bg="white")
canvas.pack()

shape = None

def draw():
    global shape
    shape = canvas.create_rectangle(50,50,130,90,fill="skyblue")

def move():
    if shape: canvas.move(shape,30,20) # 30 in X-axis, 20 in Y-axis

def copy():
    if shape:
        x1,y1,x2,y2 = canvas.coords(shape)
        canvas.create_rectangle(x1+20,y1+20,x2+20,y2+20,fill="lightgreen")

def rotate():
    if shape:
        x1,y1,x2,y2 = canvas.coords(shape)
        canvas.coords(shape,x1,y1,x1+(y2-y1),y1+(x2-x1))

def delete():
    if shape: canvas.delete(shape)


for text, func in [("Draw",draw),('Move',move),("Copy",copy),("Rotate",rotate)]:
    tk.Button(root,text=text,command=func).pack(side=tk.LEFT,padx=8,pady=8)

root.mainloop()
    