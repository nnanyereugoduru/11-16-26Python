import tkinter as tk
from tkinter import filedialog
from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib.image as mpimg

folders = {}
window = tk.Tk()
window.title("Picture Comparer")
window.geometry("500x500")

#form1 = tk.Frame(window)
#form1.pack(side="left")

# select and load images
def folder_select(listbox):
    folder_path = filedialog.askdirectory()
    if not folder_path:
        return
    folders[listbox] = Path(folder_path)
    listbox.delete(0, tk.END)
    for file in folders[listbox].glob("*.png"): # goes and grabs all the png files in the folder 
        listbox.insert(tk.END, file.name)
        print("loaded:", file.name)
def show(listbox):
    selected = listbox.curselection()
    if selected:
        choice = listbox.get(selected[0])
        image = mpimg.imread(folders[listbox] / choice) 
        plt.figure()
        plt.imshow(image)
        plt.title(choice) 
        plt.show(block=False)
def compare():
    
    sel1, sel2 = listbox1.curselection(), listbox2.curselection()
    if not (sel1 and sel2):
        return
    fig, axes = plt.subplots(1, 2, sharex=True, sharey=True)
    for ax, listbox, sel in zip(axes, (listbox1, listbox2), (sel1, sel2)):
        name = listbox.get(sel[0])
        ax.imshow(mpimg.imread(folders[listbox] / name))
        ax.set_title(name)
        ax.axis("off")
        fig.tight_layout()
        fig.canvas.manager.window.state("zoomed")  # maximize

    plt.show(block=False)
           
#buttons
#---------------------- first set

listbox1 = tk.Listbox(window, exportselection=False)
listbox1.grid(row=1, column=0, padx=2, pady=2)
folder_button = tk.Button(window, text="Select Folder", command=lambda: folder_select(listbox1))# runs on click
folder_button.grid(row=0, column=0, padx=10, pady=3)

show_button = tk.Button(window, text="show", command=lambda: show(listbox1))
show_button.grid(row=1, column=2, padx=10, pady=3)

#------------------ Second set

listbox2 = tk.Listbox(window, exportselection=False)
listbox2.grid(row=4, column=0, padx=2, pady=2)

folder_button1 = tk.Button(window, text="Select Folder", command=lambda : folder_select(listbox2))
folder_button1.grid(row=3, column=0, padx=10, pady=3)

show_button1 = tk.Button(window, text="show", command=lambda: show(listbox2))
show_button1.grid(row=3, column=2, padx=10, pady=3)
def getName():
    temp = folders[listbox1]
    temp = temp.name
    print(temp)
    temp1 = folders[listbox2]
    temp1 = temp1.name
    print(temp1)
tk.Button(window, text="Compare", command=compare).grid(row=6, column=0, pady=10)
tk.Button(window, text="names", command=getName).grid(row=5, column=0, pady=10)


window.mainloop()