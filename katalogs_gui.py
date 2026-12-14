# Filmu un spēļu kataroot v0.2 (B variants - Tkinter)
import tkinter as tk
from tkinter import messagebox
import customtkinter as ctk
import functools
from functools import partial # Bibliotēka, lai no vienas pogas dotu funkcijai vairākus argumentus

katalogs = [
    {"nosaukums": "Interstellar", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 9, "statuss": "Pabeigts"},
    {"nosaukums": "The Witcher 3", "tips": "Spēle", "zanrs": "RPG", "vertejums": 10, "statuss": "Pabeigts"},
    {"nosaukums": "Dune: Part Two", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 0, "statuss": "Plānots"},
    {"nosaukums": "Minecraft", "tips": "Spēle", "zanrs": "Sandbox", "vertejums": 8, "statuss": "Pabeigts"},
    {"nosaukums": "Good Will Hunitng", "tips": "Filma", "zanrs": "Drama", "vertejums": 10, "statuss": "Pabeigts"}
]

def atjaunot_sarakstu():
    saraksta_logs.delete(0, tk.END)
    for ieraksts in katalogs:
        teksts = f"{ieraksts['nosaukums']} ({ieraksts['tips']}) - {ieraksts['vertejums']}/10"
        saraksta_logs.insert(tk.END, teksts)

def pievienot_ierakstu(ievade_nosaukums, tips_var, ievade_zanrs, ievade_vertejums, ievade_statuss):
    n = ievade_nosaukums.get()
    t = tips_var.get()
    z = ievade_zanrs.get()
    v = int(ievade_vertejums.get())
    s = ievade_statuss.get()

    katalogs.append({
        "nosaukums": n,
        "tips": t,
        "zanrs": z,
        "vertejums": v,
        "statuss": s
    })

    ievade_nosaukums.delete(0, tk.END)
    tips_var.set("Filma")
    ievade_zanrs.delete(0, tk.END)
    ievade_vertejums.delete(0, tk.END)
    ievade_statuss.delete(0, tk.END)
    atjaunot_sarakstu()




root = tk.Tk()
root.title("Filmu un spēļu katalogs v0.2")
root.geometry("450x300")
root.configure(bg="#dbffd3") # Fona krāsa HEX formātā
root.resizable(False, False)   # Neļauj mainīt loga izmēru

virsraksts = tk.Label(
    root,
    text="Filmu un spēļu katalogs v0.2",
    font=("Arial", 15, "bold"),
    bg="#367096",
    fg="#8fdbc5",
    pady=5
)
virsraksts.pack(fill=tk.X) # fill=tk.X izstiepj pa visu loga platumu

def create_window():
    def destroy_window():
        window.destroy()
    window = tk.Toplevel(root)
    window.geometry("350x420")
    window.configure(bg="#dbffd3") # Fona krāsa HEX formātā
    window.resizable(False, False)
    virsraksts = tk.Label(
        window,
        text="Pievienot ierakstu",
        font=("Arial", 15, "bold"),
        bg="#367096",
        fg="#8fdbc5",
        pady=5
    )
    virsraksts.pack(fill=tk.X)

    tk.Label(window, text="Nosaukums:", bg="#dbffd3").pack()
    ievade_nosaukums = tk.Entry(window)
    ievade_nosaukums.pack()

    tk.Label(window, text="Tips (Filma/Spēle):", bg="#dbffd3").pack()
    tips_var = tk.StringVar(value="Filma")   # Noklusējuma vērtība
    izvelne = ctk.CTkOptionMenu(window, variable=tips_var, values=["Filma", "Spēle"]) # Izveido izvēles menu, kurā var izvēlēties no vērtīobām "Filma" vai "Spēle"
    izvelne.pack()

    tk.Label(window, text="Žanrs:", bg="#dbffd3").pack()
    ievade_zanrs = tk.Entry(window)
    ievade_zanrs.pack()

    tk.Label(window, text="Vērtējums (0-10):", bg="#dbffd3").pack()
    ievade_vertejums = tk.Entry(window)
    ievade_vertejums.pack()

    tk.Label(window, text="Statuss (Pabeigts/Plānots):", bg="#dbffd3").pack()
    ievade_statuss = tk.Entry(window)
    ievade_statuss.pack()

    pievienot = partial(pievienot_ierakstu, ievade_nosaukums, tips_var, ievade_zanrs, ievade_vertejums, ievade_statuss)
    ctk.CTkButton(window, text="Pievienot", command=pievienot and destroy_window).pack(pady=10)


tk.Label(root, text="Mans katalogs", bg="#dbffd3", pady=10).pack()

saraksta_logs = tk.Listbox(root, width=50, height=9)
saraksta_logs.pack(pady=5)

pogu_ramis = tk.Frame(root, bg="#dbffd3")
pogu_ramis.pack(pady=10)

ctk.CTkButton(
    pogu_ramis,
    text="Izveidot ierakstu",
    fg_color="#367096",
    text_color="white",
    font=("Arial", 10, "bold"),
    width=16,
    command=create_window
).grid(row=0, column=0, padx=6)

atjaunot_sarakstu()
root.mainloop()