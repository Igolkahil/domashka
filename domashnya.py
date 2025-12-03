import os
import shutil
import multiprocessing
import tkinter as tk
from tkinter import filedialog, messagebox


def archive_single_folder(parent_dir, folder_name):
    folder_path = os.path.join(parent_dir, folder_name)
    shutil.make_archive(
        base_name=folder_path,
        format="zip",
        root_dir=parent_dir,
        base_dir=folder_name
    )
    messagebox.showinfo("Done", f"Folder '{folder_name}' archived!")


def start_archiving(opened_dir_path):
    if not opened_dir_path or not os.path.isdir(opened_dir_path):
        messagebox.showerror("Error", "Select a valid folder first!")
        return

    procs = []
    for name in os.listdir(opened_dir_path):
        full = os.path.join(opened_dir_path, name)
        if os.path.isdir(full):
            p = multiprocessing.Process(target=archive_single_folder, args=(opened_dir_path, name))
            p.start()
            procs.append(p)

    for p in procs:
        p.join()

    messagebox.showinfo("Done", "All folders archived.")


def create_window():
    root = tk.Tk()
    root.title("Folder Archiver")
    root.geometry("600x400")

    txt = tk.Text(root, height=15, width=70)
    txt.pack(pady=10)

    def pick_folder():
        folder = filedialog.askdirectory()
        if folder:
            txt.insert(tk.END, folder + "\n")

    def go():
        folder_path = txt.get("1.0", tk.END).strip()
        start_archiving(folder_path)

    tk.Button(root, text="Pick Folder", command=pick_folder).pack(pady=5)
    tk.Button(root, text="Start", command=go).pack(pady=5)

    root.mainloop()


if __name__ == "__main__":
    multiprocessing.freeze_support()
    create_window()
