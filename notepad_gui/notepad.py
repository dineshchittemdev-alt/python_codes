import tkinter as tk
from tkinter import filedialog

def main():
    root = tk.Tk()
    root.title("Simple Notepad")
    text = tk.Text(root, wrap="word")
    text.pack(expand=True, fill="both")

    def save_file():
        path = filedialog.asksaveasfilename(defaultextension=".txt")
        if path:
            with open(path, "w", encoding="utf-8") as f:
                f.write(text.get("1.0", "end-1c"))

    def open_file():
        path = filedialog.askopenfilename(filetypes=[("Text files", "*.txt"), ("All files", "*.*")])
        if path:
            with open(path, "r", encoding="utf-8") as f:
                text.delete("1.0", "end")
                text.insert("1.0", f.read())

    menu = tk.Menu(root)
    file_menu = tk.Menu(menu, tearoff=False)
    file_menu.add_command(label="Open", command=open_file)
    file_menu.add_command(label="Save", command=save_file)
    menu.add_cascade(label="File", menu=file_menu)
    root.config(menu=menu)
    root.mainloop()

if __name__ == "__main__":
    main()
