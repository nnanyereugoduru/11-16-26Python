import feedparser
import tkinter as tk
import webbrowser
from tkinter import scrolledtext
from tkinter import messagebox

root = tk.Tk()
root.title("Daily Computer news")
root.geometry("800x500")

feeds = {
    "Ars Technica": "https://feeds.arstechnica.com/arstechnica/index",
    "Krebs on Security": "https://krebsonsecurity.com/feed/",
    "Hacker News": "https://hnrss.org/frontpage",

}

keywords = { "AI", "machine learning", "cybersecurity", "data", "privacy", "python", "hacks", "models", "breach"}

def getKeywords():
    output.config(state="normal")                  # allow editing while we fill it
    output.delete("1.0", tk.END)                   # clear the last results
    output.insert(tk.END, f"Keywords: {', '.join(keywords)}")
    output.config(state="disabled")                # read-only so users can't type in it

def addKeyword():
    keyword = input("Enter a keyword to add: ")
    if keyword not in keywords:
        keywords.add(keyword)
    else:
        messagebox.showinfo("Keyword Already Exists", f"{keyword} is already in the keywords list.")
    getKeywords()

def dailyNews():
    output.config(state="normal")                  # allow editing while we fill it
    output.delete("1.0", tk.END)                   # clear the last results
    output.insert(tk.END, "Loading news...\n")
    root.update()                                  # show "Loading..." right away

    output.delete("1.0", tk.END)
    count = 0
    for source, url in feeds.items():
        for entry in feedparser.parse(url).entries:
            title = entry.get("title", "")
            summary = entry.get("summary", "")
            if any(k.lower() in title.lower() or k.lower() in summary.lower() for k in keywords):
                count += 1
                output.insert(tk.END, f"Source: {source}\n")
                output.insert(tk.END, f"Title: {title}\n")

                # clickable link
                tag = f"link{count}"
                output.insert(tk.END, entry.get("link", "") + "\n", tag)
                output.tag_config(tag, foreground="blue", underline=True)
                output.tag_bind(tag, "<Button-1>",
                                lambda e, url=entry.get("link", ""): webbrowser.open(url))

                output.insert(tk.END, f"Published: {entry.get('published', 'unknown')}\n")
                output.insert(tk.END, "-" * 80 + "\n")

    if count == 0:
        output.insert(tk.END, "No matching articles found.")
    else:
        output.insert(tk.END, f"\nTotal matching articles: {count}")
    output.config(state="disabled")                # read-only so users can't type in it


button_frame = tk.Frame(root)
button_frame.pack(pady=10)

b1 = tk.Button(button_frame, text="Get Daily News", command=dailyNews)
b1.pack(side=tk.LEFT, padx=5)
b2 = tk.Button(button_frame, text="Get Keywords", command=getKeywords)
b2.pack(side=tk.LEFT, padx=5)
b3 = tk.Button(button_frame, text="Add Keyword", command=addKeyword)
b3.pack(side=tk.LEFT, padx=5)
output = scrolledtext.ScrolledText(root, wrap=tk.WORD, font=("Arial", 10))
output.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

root.mainloop()