import tkinter as tk
from tkinter import messagebox
from app.user.teacher.inscription.inscriptSubj import get_data
from session.session import session_user
from app.search.search import user_data
from app.search.search import search_subject
from app.search.search import teachSubj_data
from app.search.search import studentSubj_data
from app.session.logout import logout_user

class SelectSubTeacher(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_columnconfigure(2, weight=1)

        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)
        self.grid_rowconfigure(2, weight=1)
        self.grid_rowconfigure(3, weight=1)
        self.grid_rowconfigure(4, weight=3)

        self.controller = controller

        ###      TITTLE      ###
        self.label_welcome = tk.Label(self, text="School App", font=("Arial", 20), fg="white", bg="#1A1818")
        self.label_welcome.grid(row="0", column="0", padx=50, ipady=10, sticky="w")

        table = [1, 2, 3]
        self.indice = 0
        self.table = table
        self.datos_materias = list(search_subject())

        # Tarjeta visual
        self.canvas = tk.Canvas(self, width=300, height=200, highlightthickness=0, bg="#1A1818")
        self.canvas.grid(pady=20, padx=20, column=1, sticky="nsew", rowspan=3, columnspan=2, ipadx=50, ipady=0)
            
        # Texto dentro del canvas
        self.rects = []
        self.but = []
        for pos in range(9):  # 9 posiciones posibles (3x3)
            label = tk.Label(self.canvas, text="", font=("Arial", 18, "bold"), fg="black", bg="white", width=15, height=4)
            button_ins = tk.Button(self.canvas, text="INSCRIPTION", font=("Arial", 10), fg="white", bg="blue", relief="raised", borderwidth=5, width=10, height=2)
            row = pos % 3
            col = pos // 3
            label.grid(row=row, column=col, padx=10, pady=10, sticky="wn")
            button_ins.grid(row=row, column=col, padx=10, pady=10, sticky="es")
            self.rects.append(label)
            self.but.append(button_ins)
            
        tk.Button(self, text="<", command=self.anterior, width=5, height=2, font=("Arial", 14), bg="blue", fg="white").grid(row=2, column=0, padx=100, pady=100, sticky="w")
        tk.Button(self, text=">", command=self.siguiente, width=5, height=2, font=("Arial", 14), bg="blue", fg="white").grid(row=2, column=2, padx=100, pady=100, sticky="e")

        self.actualizar_vista()

        ###                      ###
        ### BOTONES BACK, LOGOUT ###
        ###                      ###
        self.button_back = tk.Button(
            self,
            text="BACK",
            width=8,
            borderwidth=5,
            relief="raised",
            font=("Arial", 10),
            fg="white",
            bg="blue",
            justify="center",
            command=lambda: self.controller.show_frame("profileApp")
        )
        self.button_back.grid(
            row=4,
            column=0,
            ipadx=10,
            ipady=10,
            padx=50,
            pady=10,
            sticky="w"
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
            column=2,
            padx=50,
            pady=10,
            ipadx=10,
            ipady=10,
            sticky="e"
        )
    
    def actualizar_vista(self):
        # Filtrar materias por el grupo actual (self.indice + 1 porque table es [1, 2, 3])
        grupo_actual = self.table[self.indice]
        materias_grupo = [d for d in self.datos_materias if d[1] == grupo_actual]
        
        # Actualizar cada label
        user = session_user.user_id
        for i, label in enumerate(self.rects):
            if i < len(materias_grupo):
                d = materias_grupo[i]
                label.config(text=f"{d[1]}° {d[2]}")
            else:
                label.grid_forget()

        for i, button_ins in enumerate(self.but):
            if i < len(materias_grupo):
                if self.verify_data(materias_grupo[i][0]) is True:
                    button_ins.config(state=tk.DISABLED)
                else:
                    button_ins.config(state=tk.NORMAL)
                button_ins.config(command=lambda id_subject=materias_grupo[i][0], user=user: self.send_data(id_subject, user))
            if i >= len(materias_grupo):
                button_ins.grid_forget()
                
    
    def siguiente(self):
        self.indice = (self.indice + 1) % len(self.table)
        self.actualizar_vista()

    def anterior(self):
        self.indice = (self.indice - 1) % len(self.table)
        self.actualizar_vista()

    def verify_data(self, number):
        dataTeach = teachSubj_data()
        dataStudent = studentSubj_data()

        try:
            if dataTeach and user_data()['role'] == "Teacher":
                for elem in dataTeach:
                    if number == elem['id_subject']:
                        return True
        except Exception as e:
            print("No se pudo acceder a la data: ", e)
        
        try:
            if dataTeach and user_data()['role'] == "Student":
                for elem in dataStudent:
                    if number == elem['id_subject']:
                        return True
        except Exception as e:
            print("No se pudo acceder a la data: ", e)
                
    def send_data(self, id_subject, user):
        if get_data(id_subject, user) is not False:
            self.actualizar_vista()