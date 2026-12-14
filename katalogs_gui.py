# Filmu un spēļu kataroot v0.2 (B variants - Tkinter)
import tkinter as tk
from tkinter import messagebox
import customtkinter as ctk
from CTkListbox import *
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

def filma_parada(selected_option):
    print(selected_option)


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
    window.geometry("500x400")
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

    ievades_ramis = tk.Frame(window, bg="#dbffd3")
    ievades_ramis.pack(pady = 10)

    tk.Label(ievades_ramis, text="Nosaukums:", bg="#dbffd3", font=("Arial", 12)).grid(row=0, column=0, sticky="w", padx=8, pady=10)
    ievade_nosaukums = ctk.CTkEntry(ievades_ramis)
    ievade_nosaukums.grid(row=0, column=2, sticky="w", padx=8, pady=10)

    tk.Label(ievades_ramis, text="Tips (Filma/Spēle):", bg="#dbffd3", font=("Arial", 12)).grid(row=1, column=0, sticky="w", padx=8, pady=10)
    tips_var = ctk.StringVar(value="Filma")   # Noklusējuma vērtība
    ctk.CTkOptionMenu(
        ievades_ramis, 
        variable = tips_var, 
        values = ["Filma", "Spēle"],
        fg_color = "#367096",
        button_hover_color = "#154869",
        dropdown_fg_color = "#4580A7",
        dropdown_hover_color = "#367096",
        corner_radius = 10,
        text_color = "white",
        dropdown_text_color = "white",
        font = ("Arial", 13, "bold"),
        dropdown_font = ("Arial", 11),
    ).grid(row=1, column=2, sticky="w", padx=8, pady=10)

    tk.Label(ievades_ramis, text="Žanrs:", bg="#dbffd3", font=("Arial", 12)).grid(row=2, column=0, sticky="w", padx=8, pady=10)
    ievade_zanrs = ctk.CTkEntry(ievades_ramis)
    ievade_zanrs.grid(row=2, column=2, sticky="w", padx=8, pady=10)

    tk.Label(ievades_ramis, text="Vērtējums (0-10):", bg="#dbffd3", font=("Arial", 12)).grid(row=3, column=0, sticky="w", padx=8, pady=10)
    ievade_vertejums = ctk.CTkEntry(ievades_ramis)
    ievade_vertejums.grid(row=3, column=2, sticky="w", padx=8, pady=10)

    tk.Label(ievades_ramis, text="Statuss (Pabeigts/Plānots):", bg="#dbffd3", font=("Arial", 12)).grid(row=4, column=0, sticky="w", padx=8, pady=10)
    ievade_statuss = ctk.StringVar(value="Pabeigts")   # Noklusējuma vērtība
    ctk.CTkOptionMenu(
        ievades_ramis, 
        variable = ievade_statuss, 
        values = ["Pabeigts", "Plānots"],
        fg_color = "#367096",
        button_hover_color = "#154869",
        dropdown_fg_color = "#4580A7",
        dropdown_hover_color = "#367096",
        corner_radius = 10,
        text_color = "white",
        dropdown_text_color = "white",
        font = ("Arial", 13, "bold"),
        dropdown_font = ("Arial", 11),
    ).grid(row=4, column=2, sticky="w", padx=8, pady=10)

    pievienot = partial(pievienot_ierakstu, ievade_nosaukums, tips_var, ievade_zanrs, ievade_vertejums, ievade_statuss)
    ctk.CTkButton(
        window, 
        text = "Pievienot", 
        command = pievienot and destroy_window,
        fg_color = "#367096",
        hover_color = "#154869",
        border_color = "#6496B8",
        corner_radius = 10,
        border_width = 3,
        border_spacing = 5,
        text_color = "white",
        font = ("Arial", 14, "bold"),
        height = 35,
        width = 150
    ).pack(pady=10)


tk.Label(root, text="Mans katalogs", bg="#dbffd3", pady=10).pack()

saraksta_logs = CTkListbox(
    root,
    fg_color="#367096",
    hover_color="#154869",
    border_color="#6496B8",
    highlight_color="#83ACC7",
    border_width=3,
    text_color="white",
    font=("Arial", 14, "bold"),
    command=filma_parada,
    corner_radius=10,
)
saraksta_logs.pack(fill="both", expand="True", pady=5, padx=10)

pogu_ramis = tk.Frame(root, bg="#dbffd3")
pogu_ramis.pack(pady=10)

ctk.CTkButton(
    pogu_ramis,
    text="Izveidot ierakstu",
    fg_color="#367096",
    hover_color="#154869",
    border_color="#6496B8",
    corner_radius=10,
    border_width=3,
    border_spacing=5,
    text_color="white",
    font=("Arial", 14, "bold"),
    height=35,
    width=150,
    command=create_window
).grid(row=0, column=0, padx=6)

atjaunot_sarakstu()
root.mainloop()