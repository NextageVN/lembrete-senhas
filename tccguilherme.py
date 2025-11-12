import tkinter as tk 
from tkinter import messagebox
from datetime import datetime 
import threading 
import time 

reminders = []

def add_reminder():
    tarefa = tarefa_entry.get()
    data = data_entry.get()
    horario = horario_entry.get()

    if not tarefa or not data or not horario:
        messagebox.showerror("erro","preencha todos os campos!")
        return 
    
    try:
        dt = datetime.strptime(f"{data} {horario}", "%d/%m/%Y %H:%M")
        reminders.append({" Tarefa ": tarefa, "datahora": dt })
        listbox.insert(tk.END, f"{tarefa} - {dt.strftime("%d/%m/%Y %H:%M")}")
        tarefa_entry.delete(0,tk.END)
        data_entry.delete(0,tk.END)
        horario_entry.delete(0,tk.END)

    except ValueError:
        messagebox.showerror("erro", "formato invalido! use DD/MM/YYYY para data e HH:MM para hora")

def check_reminders():
    while True:
        now = datetime.now()
        for reminder in reminders[:]:
            if reminder['datetime'] <= now:
                messagebox.showinfo("lembrete", f"Tarefa: {reminder['task']}")
                reminders.remove(reminder)
                update_listbox()
        time.sleep(5)

def update_listbox():
    listbox.delete(0, tk.END)
    for reminder in reminders:
        listbox.insert(tk.END, f"{reminder['task']} - {reminder['datatime'].strftime*('%d/%m/%Y %H:%M')}")

thread = threading.Thread(target = check_reminders, daemon = True)
thread.start()

root = tk.Tk()
root.title("Lembrete de tarefas")

tk.Label(root, text = "Tarefa:").pack()
tarefa_entry = tk.Entry(root, width=50)
tarefa_entry.pack()

tk.Label(root, text="data (DD/MM/YYYY):").pack()
data_entry = tk.Entry(root, width=50)
data_entry.pack()

tk.Label(root, text ="hora (HH:MM):").pack()
horario_entry = tk.Entry(root, width=50)
horario_entry.pack()

butao = tk.Button(root, text = "adiciona lembrete", command = add_reminder)
butao.pack()

listbox = tk.Listbox(root, width=50, height=50)
listbox.pack()

root.mainloop()