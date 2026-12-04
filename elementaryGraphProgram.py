import os
import csv
import pandas as pd
import matplotlib.pyplot as plt
import tkinter as tk
from tkinter import filedialog

root = tk.Tk()
root.title("Elementary Graph Program")
root.geometry("400x300")
def plot_graph(data):
    data.plot()
    plt.grid()
    plt.show()
def choose_file():
    file_path = tk.filedialog.askopenfilename(filetypes=[("excel files", "*.xlsx")])
    if file_path:
        data = pd.read_excel(file_path)
        plot_graph(data)

tk.Button(root, text="choose csv file", command=choose_file).pack(pady=10)

root.mainloop()