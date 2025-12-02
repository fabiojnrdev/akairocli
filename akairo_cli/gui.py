import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from pathlib import Path
from core import rename_files, convert_images, organize_pdfs


def run_rename():
    directory = filedialog.askdirectory(title="Selecione o diretório")
    if not directory:
        return

    prefix = prefix_entry.get()
    if not prefix:
        messagebox.showerror("Erro", "Digite um prefixo")
        return

    files = [f for f in Path(directory).iterdir() if f.is_file()]

    progress["maximum"] = len(files)
    progress["value"] = 0

    for idx, file in enumerate(files):

        new_name = f"{prefix}_{idx}{file.suffix}"
        file.rename(Path(directory) / new_name)

        progress["value"] = idx + 1
        window.update_idletasks()

    messagebox.showinfo("Sucesso", "Arquivos renomeados com sucesso!")


def run_convert():
    directory = filedialog.askdirectory(title="Selecione o diretório")
    if not directory:
        return

    target_format = format_entry.get()
    if not target_format:
        messagebox.showerror("Erro", "Digite o formato alvo (ex: png)")
        return

    files = [f for f in Path(directory).iterdir() if f.is_file()]

    progress["maximum"] = len(files)
    progress["value"] = 0

    for idx, file in enumerate(files):
        convert_images(directory, target_format)

        progress["value"] = idx + 1
        window.update_idletasks()

    messagebox.showinfo("Sucesso", "Imagens convertidas com sucesso!")


def run_organize():
    directory = filedialog.askdirectory(title="Selecione o diretório")
    if not directory:
        return

    files = [f for f in Path(directory).iterdir() if f.is_file()]

    progress["maximum"] = len(files)
    progress["value"] = 0

    for idx, file in enumerate(files):
        organize_pdfs(directory)

        progress["value"] = idx + 1
        window.update_idletasks()

    messagebox.showinfo("Sucesso", "PDFs organizados com sucesso!")



window = tk.Tk()
window.title("Akairo ")
window.geometry("450x400") 
window.resizable(False, False)

container = tk.Frame(window, padx=20, pady=20)
container.pack(fill="both", expand=True)

# Barra de progresso
progress = ttk.Progressbar(container, mode="determinate")
progress.pack(fill="x", pady=15)


# Renomear
tk.Label(container, text="Prefixo para renomear:").pack(anchor="w")
prefix_entry = tk.Entry(container, width=30)
prefix_entry.pack()
tk.Button(container, text="Renomear arquivos", width=25, command=run_rename).pack(pady=8)


# Converter
tk.Label(container, text="Formato para converter (ex: png):").pack(anchor="w")
format_entry = tk.Entry(container, width=30)
format_entry.pack()
tk.Button(container, text="Converter imagens", width=25, command=run_convert).pack(pady=8)


# Organizar PDFs
tk.Button(container, text="Organizar PDFs", width=25, command=run_organize).pack(pady=8)


window.mainloop()
