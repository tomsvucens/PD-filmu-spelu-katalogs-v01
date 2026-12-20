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
    saraksta_logs.delete(0, "END")
    if sakartot.get() == "Plānots":
        tikai_planoti = True
    else:
        tikai_planoti = False

    if sakartot.get() == "Pabeigts":
        tikai_pabeigti = True
    else:
        tikai_pabeigti = False

    for ieraksts in katalogs:
        if tikai_planoti and ieraksts['statuss'] != "Plānots":
            continue
        elif tikai_pabeigti and ieraksts['statuss'] != "Pabeigts":
            continue

        teksts = f"{ieraksts['nosaukums']} ({ieraksts['tips']}) - {ieraksts['vertejums']}/10"
        saraksta_logs.insert("END", teksts)

def filma_parada(selected_option):
    print(selected_option)

root = tk.Tk()
root.title("Filmu un spēļu katalogs v0.3")
root.geometry("500x500")
root.configure(bg="#6075a4") # Fona krāsa HEX formātā
root.resizable(False, False)   # Neļauj mainīt loga izmēru

virsraksts = tk.Label(
    root,
    text="Filmu un spēļu katalogs v0.3",
    font=("Arial", 15, "bold"),
    bg="#051f5c",
    fg="white",
    pady=10
)
virsraksts.pack(fill=tk.X) # fill=tk.X izstiepj pa visu loga platumu

def sakartot_vertibas(sakartot):
    if sakartot == "Vērtējuma":
        katalogs.sort(key=lambda x: x["vertejums"], reverse=True)
        atjaunot_sarakstu()
    elif sakartot == "Alfabēta":
        katalogs.sort(key=lambda x: x["nosaukums"])
        atjaunot_sarakstu()
    else:
        atjaunot_sarakstu()

def create_window():

    def pievienot_ierakstu():
        try:
            n = ievade_nosaukums.get()
            t = tips_var_var.get()
            z = ievade_zanrs.get()
            v = int(ievade_vertejums.get())
            if not(0 <= v <= 10):
                messagebox.showerror("Kļūda", "Vērtējumam jābut 0-10 intervālā!")
                return              
            s = ievade_statuss_var.get()
        except ValueError:
            messagebox.showerror("Kļūda", "Nekorektas vērtības! (Tukšas un/vai nav skaitlis)")
            return
        
        katalogs.append({
            "nosaukums": n,
            "tips": t,
            "zanrs": z,
            "vertejums": v,
            "statuss": s
        })

        ievade_nosaukums.delete(0, tk.END)
        tips_var_var.set("Filma")
        ievade_zanrs.delete(0, tk.END)
        ievade_vertejums.delete(0, tk.END)
        ievade_statuss_var.set("Pabeigts")
        window.destroy()
        atjaunot_sarakstu()

    window = tk.Toplevel(root)
    window.geometry("500x400")
    window.configure(bg="#6075a4") # Fona krāsa HEX formātā
    window.resizable(False, False)
    virsraksts = tk.Label(
        window,
        text="Pievienot ierakstu",
        font=("Arial", 15, "bold"),
        bg="#051f5c",
        fg="white",
        pady=10
    )
    virsraksts.pack(fill=tk.X)

    ievades_ramis = tk.Frame(window, bg="#6075a4")
    ievades_ramis.pack(pady = 15)

    tk.Label(ievades_ramis, text="Nosaukums:", bg="#6075a4", font=("Arial", 12)).grid(row=0, column=0, sticky="w", padx=8, pady=10)
    ievade_nosaukums = ctk.CTkEntry(ievades_ramis, corner_radius = 8, border_color = "#bababa")
    ievade_nosaukums.grid(row=0, column=2, sticky="w", padx=8, pady=10)

    tk.Label(ievades_ramis, text="Tips (Filma/Spēle):", bg="#6075a4", font=("Arial", 12)).grid(row=1, column=0, sticky="w", padx=8, pady=10)
    tips_var_var = ctk.StringVar(value="Filma")   # Noklusējuma vērtība
    ctk.CTkOptionMenu(
        ievades_ramis, 
        variable=tips_var_var,
        values = ["Filma", "Spēle"],
        fg_color = "#013374",
        dropdown_hover_color = "#013374",
        button_hover_color = "#12407d",
        button_color="#051f5c",
        dropdown_fg_color = "#12407d",
        corner_radius = 8,
        text_color = "white",
        dropdown_text_color = "white",
        font = ("Arial", 13, "bold"),
        dropdown_font = ("Arial", 12),
    ).grid(row=1, column=2, sticky="w", padx=8, pady=10)

    tk.Label(ievades_ramis, text="Žanrs:", bg="#6075a4", font=("Arial", 12)).grid(row=2, column=0, sticky="w", padx=8, pady=10)
    ievade_zanrs = ctk.CTkEntry(ievades_ramis, corner_radius = 8, border_color = "#bababa")
    ievade_zanrs.grid(row=2, column=2, sticky="w", padx=8, pady=10)

    tk.Label(ievades_ramis, text="Vērtējums (0-10):", bg="#6075a4", font=("Arial", 12)).grid(row=3, column=0, sticky="w", padx=8, pady=10)
    ievade_vertejums = ctk.CTkEntry(ievades_ramis, corner_radius = 8, border_color = "#bababa")
    ievade_vertejums.grid(row=3, column=2, sticky="w", padx=8, pady=10)

    tk.Label(ievades_ramis, text="Statuss (Pabeigts/Plānots):", bg="#6075a4", font=("Arial", 12)).grid(row=4, column=0, sticky="w", padx=8, pady=10)
    ievade_statuss_var = ctk.StringVar(value="Pabeigts")   # Noklusējuma vērtība
    ctk.CTkOptionMenu(
        ievades_ramis, 
        variable =  ievade_statuss_var, 
        values = ["Pabeigts", "Plānots"],
        fg_color = "#013374",
        dropdown_hover_color = "#013374",
        button_hover_color = "#12407d",
        button_color="#051f5c",
        dropdown_fg_color = "#12407d",
        corner_radius = 8,
        text_color = "white",
        dropdown_text_color = "white",
        font = ("Arial", 13, "bold"),
        dropdown_font = ("Arial", 12),
    ).grid(row=4, column=2, sticky="w", padx=8, pady=10)

    ctk.CTkButton(
        window, 
        text = "Pievienot", 
        command = pievienot_ierakstu,
        fg_color = "#051f5c",
        hover_color = "#12407d",
        border_color = "#bababa",
        corner_radius = 10,
        border_width = 2,
        border_spacing = 5,
        text_color = "white",
        font = ("Arial", 16, "bold"),
        height = 45,
        width = 170
    ).pack(pady=15)

ramis = tk.Frame(root, bg="#6075a4")
ramis.pack(pady=10)

ctk.CTkLabel(ramis, text="Mans katalogs", font=("Arial", 18, "bold"), text_color="white", pady=5).grid(row=0, column=0, padx=15)


ctk.CTkLabel(ramis, text="Sakārtot pēc:", font=("Arial", 14), text_color="white").grid(row=0, column=1, sticky="w", padx=8)
sakartot = ctk.StringVar(value="Vērtējuma")
ctk.CTkOptionMenu(
    ramis,
    variable = sakartot,
    values = ["Vērtējuma", "Alfabēta", "Pabeigts", "Plānots"],
    fg_color = "#013374",
    dropdown_hover_color = "#013374",
    button_hover_color = "#12407d",
    button_color="#051f5c",
    dropdown_fg_color = "#12407d",
    corner_radius = 8,
    text_color = "white",
    dropdown_text_color = "white",
    font = ("Arial", 13, "bold"),
    dropdown_font = ("Arial", 12),
    command = sakartot_vertibas,
).grid(row=0, column=2, sticky="w", padx=8, pady=10)

saraksta_logs = CTkListbox(
    root,
    fg_color="#051f5c",
    hover_color="#12407d",
    border_color="#bababa",
    highlight_color="#6075a4",
    border_width=2,
    text_color="white",
    font=("Arial", 14, "bold"),
    command=filma_parada,
    corner_radius=10,
)
saraksta_logs.pack(fill="both", expand="True", pady=5, padx=10)

ctk.CTkButton(
    root,
    text="Izveidot ierakstu",
    fg_color="#051f5c",
    hover_color="#12407d",
    border_color="#bababa",
    corner_radius=10,
    border_width=2,
    border_spacing=5,
    text_color="white",
    font=("Arial", 16, "bold"),
    height = 45,
    width = 170,
    command=create_window
).pack(pady=15)

atjaunot_sarakstu()
root.mainloop()