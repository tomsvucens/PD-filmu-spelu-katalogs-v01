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
    {"nosaukums": "Good Will Hunting", "tips": "Filma", "zanrs": "Drāma", "vertejums": 10, "statuss": "Pabeigts"}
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

root = tk.Tk()
root.title("Filmu un spēļu katalogs v0.3")
root.geometry("800x450")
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

def filma_parada(selected_option):
    izveletais = selected_option.split()
    nosaukums = ""
    for n in range(len(izveletais)):
        if izveletais[n] != "(Filma)" and izveletais[n] != "(Spēle)":
            if izveletais[n+1] == "(Filma)" or izveletais[n+1] == "(Spēle)":
                nosaukums += izveletais[n]
            else:
                nosaukums += izveletais[n] + " "
        else:
            break
    izveleta_nosaukums.set(value = nosaukums)

    for ieraksts in katalogs:
        if ieraksts["nosaukums"] == nosaukums:
            n = katalogs.index(ieraksts)

    if katalogs[n]["statuss"] == "Pabeigts":
        izveleta_statuss_txt.configure(text_color = "green")
    elif katalogs[n]["statuss"] == "Plānots":
        izveleta_statuss_txt.configure(text_color = "red")

    if katalogs[n]["vertejums"] < 3:
        izveleta_vertejums_txt.configure(text_color = "red")
    elif 3 <= katalogs[n]["vertejums"] < 5:
        izveleta_vertejums_txt.configure(text_color = "orange")
    elif 5 <= katalogs[n]["vertejums"] < 8:
        izveleta_vertejums_txt.configure(text_color = "yellow")
    elif 8 <= katalogs[n]["vertejums"] < 10:
        izveleta_vertejums_txt.configure(text_color = "green")
    elif katalogs[n]["vertejums"] == 10:
        izveleta_vertejums_txt.configure(text_color = "blue")

    izveleta_tips.set(value = katalogs[n]["tips"])
    izveleta_zanrs.set(value = katalogs[n]["zanrs"])
    izveleta_vertejums.set(value = f"{katalogs[n]["vertejums"]} / 10")
    izveleta_statuss.set(value = katalogs[n]["statuss"])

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

    ctk.CTkLabel(ievades_ramis, text="Nosaukums:", font=("Arial", 14), text_color="white").grid(row=0, column=0, sticky="w", padx=8, pady=10)
    ievade_nosaukums = ctk.CTkEntry(ievades_ramis, corner_radius = 8, border_color = "#bababa")
    ievade_nosaukums.grid(row=0, column=2, sticky="w", padx=8, pady=10)

    ctk.CTkLabel(ievades_ramis, text="Tips (Filma/Spēle):", font=("Arial", 14), text_color="white").grid(row=1, column=0, sticky="w", padx=8, pady=10)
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

    ctk.CTkLabel(ievades_ramis, text="Žanrs:", font=("Arial", 14), text_color="white").grid(row=2, column=0, sticky="w", padx=8, pady=10)
    ievade_zanrs = ctk.CTkEntry(ievades_ramis, corner_radius = 8, border_color = "#bababa")
    ievade_zanrs.grid(row=2, column=2, sticky="w", padx=8, pady=10)

    ctk.CTkLabel(ievades_ramis, text="Vērtējums (0-10):", font=("Arial", 14), text_color="white").grid(row=3, column=0, sticky="w", padx=8, pady=10)
    ievade_vertejums = ctk.CTkEntry(ievades_ramis, corner_radius = 8, border_color = "#bababa")
    ievade_vertejums.grid(row=3, column=2, sticky="w", padx=8, pady=10)

    ctk.CTkLabel(ievades_ramis, text="Statuss (Pabeigts/Plānots):", font=("Arial", 14), text_color="white").grid(row=4, column=0, sticky="w", padx=8, pady=10)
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

main_menu = tk.Frame(root, bg="#6075a4", pady=20, padx=20)
main_menu.pack(anchor="center", fill="both")

main = tk.Frame(main_menu, bg="#6075a4")
main.grid(column=0, row=0, sticky="nw")

header = tk.Frame(main, bg="#6075a4")
header.grid(row=0)

saraksts = tk.Frame(main, bg="#6075a4")
saraksts.grid(row=1)

ctk.CTkLabel(header, text="Mans katalogs", font=("Arial", 18, "bold"), text_color="white", pady=5).grid(row=0, column=0, padx=15)


ctk.CTkLabel(header, text="Sakārtot pēc:", font=("Arial", 14), text_color="white").grid(row=0, column=1, sticky="w", padx=8)
sakartot = ctk.StringVar(value="Vērtējuma")
ctk.CTkOptionMenu(
    header,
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
    saraksts,
    fg_color="#051f5c",
    hover_color="#12407d",
    border_color="#bababa",
    highlight_color="#6075a4",
    border_width=2,
    text_color="white",
    font=("Arial", 14, "bold"),
    command= filma_parada,
    corner_radius=10,
    width=400,
    height=200
)
saraksta_logs.grid(row=0, pady=5, padx=10)

ctk.CTkButton(
    saraksts,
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
).grid(row=1, pady=15)

info = tk.Frame(main_menu, bg="#6075a4")
info.grid(column=1, row=0, stick="ne", pady=10, padx=20)

info_header = tk.Frame(info, bg="#6075a4")
info_header.grid(row=0, sticky="w")

info_main = tk.Frame(info, bg="#6075a4")
info_main.grid(row=1, pady=30, sticky="w")

ctk.CTkLabel(info_header, text="Atlasītais ieraksts", font=("Arial", 16), text_color="white").grid(row=0, column=0, sticky="w", padx=20)
izveleta_nosaukums = ctk.StringVar(value="")
ctk.CTkLabel(info_header, textvariable=izveleta_nosaukums, font=("Arial", 20, "bold"), text_color="white").grid(row=1, column=0, sticky="w", padx=20)


ctk.CTkLabel(info_main, text="Tips:", font=("Arial", 16), text_color="white").grid(row=0, column=0, sticky="w", padx=20)
izveleta_tips = ctk.StringVar(value="")
ctk.CTkLabel(info_main, textvariable=izveleta_tips, font=("Arial", 18, "bold"), text_color="white").grid(row=0, column=1, sticky="e", padx=30)

ctk.CTkLabel(info_main, text="Žanrs:", font=("Arial", 16), text_color="white").grid(row=1, column=0, sticky="w", padx=20)
izveleta_zanrs = ctk.StringVar(value="")
ctk.CTkLabel(info_main, textvariable=izveleta_zanrs, font=("Arial", 18, "bold"), text_color="white").grid(row=1, column=1, sticky="e", padx=30)

ctk.CTkLabel(info_main, text="Vērtējums:", font=("Arial", 16), text_color="white").grid(row=2, column=0, sticky="w", padx=20)
izveleta_vertejums = ctk.StringVar(value="")
izveleta_vertejums_txt = ctk.CTkLabel(info_main, textvariable=izveleta_vertejums, font=("Arial", 18, "bold"), text_color="white")
izveleta_vertejums_txt.grid(row=2, column=1, sticky="e", padx=30)

ctk.CTkLabel(info_main, text="Statuss:", font=("Arial", 16), text_color="white").grid(row=3, column=0, sticky="w", padx=20)
izveleta_statuss = ctk.StringVar(value="")
izveleta_statuss_txt = ctk.CTkLabel(info_main, textvariable=izveleta_statuss, font=("Arial", 18, "bold"), text_color="white")
izveleta_statuss_txt.grid(row=3, column=1, sticky="e", padx=30)

atjaunot_sarakstu()
root.mainloop()