import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from app.session.logout import logout_user
from app.search.search import user_data, admin_data
from app.search.search import studentSubj_data
from app.search.search import teachSubj_data
from app.search.search import search_subject

class indexSubject(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_columnconfigure(2, weight=1)
        self.grid_columnconfigure(3, weight=1)
        self.grid_columnconfigure(4, weight=1)

        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)
        self.grid_rowconfigure(2, weight=1)
        self.grid_rowconfigure(3, weight=1)
        self.grid_rowconfigure(4, weight=1)
        self.grid_rowconfigure(5, weight=1)
        self.grid_rowconfigure(6, weight=1)
        self.grid_rowconfigure(7, weight=1)
        self.grid_rowconfigure(8, weight=1)
        self.controller = controller

        ###     DATO FOR ALL FRAME      ###
        self.subject = int()
        self.subjects = search_subject()


        ###     TITTLE FRAME     ###
        self.label_welcome = tk.Label(self, text="School App", font=("Arial", 20), fg="white", bg="#1A1818")
        self.label_welcome.grid(row="0", column="0", padx=50, ipady=10, sticky="w")

        ###     NAVBAR FRAME     ###
        self.button_perfil = tk.Button(
            self,
            text="PERFIL",
            width=8,
            borderwidth=5,
            relief="raised",
            font=("Arial", 10),
            fg="white",
            bg="blue",
            justify="center",
        )
        self.button_perfil.grid(
            row=0,
            column=4,
            padx=155,
            pady=10,
            ipadx=10,
            ipady=10,
            sticky="e"
        )
        self.logout = tk.Button(
            self,
            text="LOGOUT",
            width=8,
            borderwidth=5,
            relief="raised",
            font=("Arial", 10),
            fg="white",
            bg="red",
            justify="center",
            command=lambda: self.button_logout()
        )
        self.logout.grid(
            row=0,
            column=4,
            padx=50,
            pady=10,
            ipadx=10,
            ipady=10,
            sticky="e"
        )
    

        self.canvas_all = tk.Canvas(self, bg="#1A1818")
        scrollbar = ttk.Scrollbar(self, orient="vertical", command=self.canvas_all.yview)

        scrollable_frame = tk.Frame(self.canvas_all, bg="#1A1818")
        scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas_all.configure(scrollregion=self.canvas_all.bbox("all"))
        )

        self.canvas_all.create_window((0, 0), window=scrollable_frame, anchor="nw")
        self.canvas_all.configure(yscrollcommand=scrollbar.set)
        self.canvas_all.grid(row=2, column=0, padx=50, pady=10, columnspan=5, rowspan=6, sticky="nswe")
        scrollbar.grid(row=2, rowspan=6, padx=60, pady=20, column=4, sticky="nse")

        self.title = tk.Label(self, text="Subject - ", font=("Arial", 16), fg="white", bg="#1A1818", height=1)
        self.title.grid(
            row=1, column=0, ipadx=1, padx=50, pady=1, sticky="w"
        )

        ttk.Separator(self, orient="horizontal").grid(
            row=1, column=0, columnspan=5, sticky="ews", padx=50, pady=1
        )

        for i in range(60):
            item = tk.Frame(scrollable_frame, bd=1, relief="solid", bg="#1A1818")
            item.grid(row=i, column=0, columnspan=5, sticky="we", pady=5)

            self.label = tk.Label(item, text="NULL", font=("Arial", 12), justify="left", bg="#1A1818", fg="white")
            self.label.grid(row=i, column=0, sticky="we")


    def recibir_dato(self, dato):
        self.subject = dato
        for i, gnomo in enumerate(self.subjects):
            if self.subject == gnomo[0]:
                self.title.config(text=f"Subject - {gnomo[1]}° {gnomo[2]}")
