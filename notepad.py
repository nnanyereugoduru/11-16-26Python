import tkinter as tk
from tkinter import filedialog

root = tk.Tk()
root.title("copybox")
root.geometry("400x400")
def save():
    global text
    t = text.get("1.0", "end-1c")
    saveLocation = filedialog.asksaveasfile()
    if saveLocation:
        with open(saveLocation, "w") as file:
            file.write(t)
def wordcount():
    global text
    t = text.get("1.0", "end-1c")
    words = len(t.split())
    print(f"Word count: {words}")


b1 = tk.Button(root, text="save", command=save)
b2 = tk.Button(root, text="Word Count", command=wordcount)
b2.pack(side="bottom", anchor="nw")
b1.pack(side="bottom", anchor="nw")
text = tk.Text(root, font=("times new roman", 12))
text.pack(fill="both", expand=True)
root.mainloop()


