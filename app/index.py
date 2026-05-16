import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from app.session.logout import logout_user
from session.session import session_user
from app.search.search import user_data, admin_data
from app.search.search import studentSubj_data
from app.search.search import teachSubj_data
from app.search.search import search_subject

class indexApp(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_columnconfigure(2, weight=1)
        self.grid_columnconfigure(3, weight=1)
        self.grid_columnconfigure(4, weight=1)
        self.grid_columnconfigure(5, weight=1)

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


        ###  NAVBAR  ###
        self.label_welcome = tk.Label(self, text="School App", font=("Arial", 20), fg="white", bg="#1A1818")
        self.label_welcome.grid(row="0", column="0", padx=50, ipady=10, sticky="w")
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


        ###  SEND DATA  ###
        self.subject = ""


        ### VIEW PROJECTS  ###
        table = [1, 2]
        self.indice = 0
        self.table = table
        self.subj_stud = studentSubj_data()
        self.subj_teach = teachSubj_data()
        pady = 20
        
        self.canvas = tk.Canvas(self, highlightthickness=0, bg="#1A1818")
        self.canvas.grid(row=1, column=0, rowspan=7, columnspan=3)

        tk.Label(self, text="Class", font=("Arial", 16), fg="white", bg="#1A1818", width=5, height=2).grid(
            row=1, column=0, ipadx=1, padx=100)
        tk.Label(self, text="Status", font=("Arial", 16), fg="white", bg="#1A1818", width=5, height=2).grid(
            row=1, column=1, ipadx=1, padx=10)
        tk.Label(self, text="Button", font=("Arial", 16), fg="white", bg="#1A1818", width=5, height=2).grid(
            row=1, column=2, ipadx=1, padx=100)
        
        self.names = []
        self.status = []
        self.button = []

        ###  LIST SUBJECTS  ###
        for sub in range(5):
            label_name = tk.Label(self.canvas, text="hola", font=("Arial", 11), fg="white", bg="#1A1818", width=12, height=2)
            label_name.grid(row=sub, column=0, padx=1, ipadx=20, pady=pady)

            label_status = tk.Label(self.canvas, text="Status", font=("Arial", 11), fg="white", bg="#1A1818", width=12, height=2)
            label_status.grid(row=sub, column=1, padx=15, ipadx=25, sticky="ew")

            label_button = tk.Button(self.canvas, text="VIEW", width=5, height=1, relief="raised", borderwidth=5, font=("Arial", 10), bg="green", fg="white")
            label_button.grid(row=sub, column=2, padx=20, ipadx=25, sticky="ew")
            
            self.names.append(label_name)
            self.status.append(label_status)
            self.button.append(label_button)

            ###  SEPARATOR EXCEL  ###
            for i in range(7):
                ttk.Separator(self, orient='horizontal').grid(row=0, column=0, columnspan=3, sticky="ews", padx=50, pady=1)
                ttk.Separator(self, orient='horizontal').grid(row=1, column=0, columnspan=3, sticky="ews", padx=50, pady=1)
                ttk.Separator(self, orient='horizontal').grid(row=i, column=0, columnspan=3, sticky="ews", padx=50, pady=1)
                ttk.Separator(self, orient='vertical').grid(row=1, column=0, rowspan=6, sticky="wns", padx=50, pady=1)
                ttk.Separator(self, orient='vertical').grid(row=1, column=0, rowspan=6, sticky="ens", padx=50, pady=1)
                ttk.Separator(self, orient='vertical').grid(row=1, column=2, rowspan=6, sticky="wns", padx=50, pady=1)
                ttk.Separator(self, orient='vertical').grid(row=1, column=2, rowspan=6, sticky="ens", padx=50, pady=1)

        tk.Button(self, text="<", command=self.former, height=2, relief="raised", borderwidth=5, font=("Arial", 12), bg="green", fg="white").grid(
            row=7, column=0, padx=100, pady=20, sticky="we")
        tk.Button(self, text="", width=1, height=2, relief="raised", borderwidth=5, font=("Arial", 12), bg="green", fg="white").grid(
            row=7, column=1, padx=10, pady=10, sticky="we")
        tk.Button(self, text=">", command=self.next, height=2, relief="raised", borderwidth=5, font=("Arial", 12), bg="green", fg="white").grid(
            row=7, column=2, padx=100, pady=10, sticky="we")

        self.update_view()


        ###  LABEL PROJECTS  ###
        self.canvas_2 = tk.Canvas(self, bg="#1A1818")
        scrollbar = ttk.Scrollbar(self, orient="vertical", command=self.canvas_2.yview)

        scrollable_frame = tk.Frame(self.canvas_2, bg="#1A1818")
        scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas_2.configure(scrollregion=self.canvas_2.bbox("all"))
        )
        
        tk.Label(
            self,
            text="PRACTIC WORKS",
            font=("Arial", 16),
            fg="white",
            bg="#1A1818",
            height=2,
        ).grid(
            row=1,
            column=3,
            ipadx=1,
            padx=50,
            pady=10,
            sticky="w"
        )
        
        ### LINE SEPARATOR ###
        ttk.Separator(
            self,
            orient="horizontal"
        ).grid(
            row=1,
            column=3,
            columnspan=2,
            sticky="ews",
            padx=50,
            pady=10
        )
        
        self.canvas_2.create_window((0, 0), window=scrollable_frame, anchor="nw")
        self.canvas_2.configure(yscrollcommand=scrollbar.set)
        self.canvas_2.grid(row=2, column=3, padx=60, columnspan=3, rowspan=3, sticky="nswe")
        scrollbar.grid(row=2, rowspan=3, padx=60, column=4, sticky="nse")

        self.proj_name = []
        self.proj_expired = []
        self.proj_button = []

        ### LIST PROJECTS ###
        for i in range(len(search_subject())):
            item = tk.Frame(scrollable_frame, bd=1, relief="solid", bg="#1A1818")
            item.grid(row=i, column=3, columnspan=3, sticky="we", pady=5)

            label = tk.Label(item, text=f"Elementooooooooooo {i}", font=("Arial", 12), justify="left", width=25, bg="#1A1818", fg="white")
            label.grid(row=i, column=3, sticky="w")

            label2 = tk.Label(item, text="EXPIRE: 20-3-2026", font=("Arial", 12), width=20, bg="#1A1818", fg="white")
            label2.grid(row=i, column=4, sticky="we")

            button = tk.Button(item, text="VIEW", font=("Arial", 12), width=7, bg="green", fg="white", borderwidth=5, relief="raised")
            button.grid(row=i, column=5, sticky="e", ipadx=15, padx=20)

            self.proj_name.append(label)
            self.proj_expired.append(label2)
            self.proj_button.append(button)

        self.proj_data()

        
        ###   VIEW EXAMS   ###
        self.canvas_3 = tk.Canvas(self, bg="#1A1818", height=100)
        scrollbar_2 = ttk.Scrollbar(self, orient="vertical", command=self.canvas_3.yview)

        scrollable_frame_2 = tk.Frame(self.canvas_3, bg="#1A1818")
        scrollable_frame_2.bind(
            "<Configure>",
            lambda e: self.canvas_3.configure(scrollregion=self.canvas_3.bbox("all"))
        )

        tk.Label(
            self,
            text="EXAMS",
            font=("Arial", 16),
            fg="white",
            bg="#1A1818",
            height=2,
        ).grid(
            row=5,
            column=3,
            ipadx=1,
            padx=50,
            pady=10,
            sticky="w"
        )

        ### LINE SEPARATOR ###
        ttk.Separator(
            self,
            orient="horizontal"
        ).grid(
            row=5,
            column=3,
            columnspan=2,
            sticky="ews",
            padx=50,
            pady=10,
        )

        self.canvas_3.create_window((0, 0), window=scrollable_frame_2, anchor="nw")
        self.canvas_3.configure(yscrollcommand=scrollbar_2.set)
        self.canvas_3.grid(row=6, column=3, padx=60, pady=20, columnspan=3, rowspan=2, sticky="nswe")
        scrollbar_2.grid(row=6, rowspan=2, padx=60, pady=20, column=4, sticky="nse")

        self.exam_name = []
        self.exam_expired = []
        self.exam_button = []

        ### LIST EXAMS ###
        for e in range(20):
            item_1 = tk.Frame(scrollable_frame_2, bd=1, relief="solid", bg="#1A1818", height=600)
            item_1.grid(row=e, column=3, sticky="we", pady=5)

            label_1 = tk.Label(item_1, width=25, text=f"Elementoooooo {e}", font=("Arial", 12), justify="left", bg="#1A1818", fg="white")
            label_1.grid(row=e, column=3, sticky="w")

            label_2 = tk.Label(item_1, width=20, text="EXPIRE: 20-3-2026", font=("Arial", 12), justify="left", bg="#1A1818", fg="white")
            label_2.grid(row=e, column=4, sticky="we")

            button = tk.Button(item_1, width=7, text="VIEW", font=("Arial", 12), bg="green", fg="white", borderwidth=5, relief="raised")
            button.grid(row=e, column=5, sticky="e", ipadx=15, padx=20)

            self.exam_name.append(label_1)
            self.exam_expired.append(label_2)
            self.exam_button.append(button)

        self.exam_data()


    ###  LOGOUT FUNCTION  ###
    def button_logout(self):
        if logout_user() is not None:
            self.controller.show_frame("registerEntry")
            messagebox.showinfo("Logout", "Has cerrado sesión exitosamente.")
        else:
            messagebox.showerror("Error", "Error al cerrar sesión. Intente nuevamente.")


    ###  REDIRECT USER PERFIL  ###
    def update_user_id(self):
        user = user_data()
        self.button_perfil.config(text=f"{user['name']} {user['last_name']}")
        self.button_perfil.config(command=lambda: self.controller.show_frame("profileApp"))


    ###  EXTRACT USER ROLE  ###
    def user_role(self):
        role_user = user_data()['role']
        if role_user == "Student":
            return self.subj_stud
        else:
            return self.subj_teach


    ### UPDATE LIST SUBJECTS  ###
    def update_view(self):
        user_subject_ids = [d['id_subject'] for d in self.user_role()]
        group_subjects_user = [s for s in search_subject() if s[0] in user_subject_ids]

        start = self.indice * 5
        end = start + 5
        visible = group_subjects_user[start:end]

        for i, label_name in enumerate(self.names):
            if i < len(visible):
                data = visible[i]
                if data is not None:
                    label_name.config(text=f"{data[1]}° {data[2]}")
                else:
                    label_name.config(text="")
            else:
                label_name.config(text="")

        for i, label_status in enumerate(self.status):
            if i < len(visible):
                data = "In progress"
                if data is not None:
                    label_status.config(text=f"{data}")
                else:
                    label_status.config(text="")
            else:
                label_status.config(text="")

        for i, label_button in enumerate(self.button):
            if i < len(visible):
                label_button.grid()
                data = visible[i]
                label_button.config(command=lambda data=data[0]: self.send_data(data))
            else:
                label_button.grid_remove()

    def send_data(self, data):
        frame = self.controller.frames['indexSubject']
        frame.recibir_dato(data)
        self.controller.show_frame('indexSubject')


    ###  NEXT SUBJECTS LIST  ###
    def next(self):
        if len(self.names) > len(self.user_role()):
            pass
        else:
            self.indice = (self.indice + 1) % len(self.table)
            self.update_view()


    ###  FORMER SUBJECTS LIST  ###
    def former(self):
        if len(self.names) > len(self.user_role()):
            pass
        else:
            self.indice = (self.indice - 1) % len(self.table)
            self.update_view()


    ###  DATA PROJECTS FROM USER  ###
    def proj_data(self):
        # lista = [self.proj_name, self.proj_expired, self.proj_button]
        # for name in lista:
        for g, name in enumerate(self.proj_name):
            name.config(text=f"{search_subject()[g][1]}° {search_subject()[g][2]}")
        for h, expired in enumerate(self.proj_expired):
            expired.config(text="EXPIRED: 20/3/15")
        for i, button in enumerate(self.proj_button):
            button.config(command=lambda data=search_subject()[i]: messagebox.showinfo("INFO SUBJECT", f"{data[1]}° {data[2]}"))


    ###  DATA EXAMS FROM USER  ###
    def exam_data(self):
        for g, name in enumerate(self.exam_name):
            name.config(text=f"{search_subject()[g][2]}")
        for h, expired in enumerate(self.exam_expired):
            expired.config(text="EXPIRED: 20/3/15")
        for i, button in enumerate(self.exam_button):
            button.config(command=lambda data=search_subject()[i]: messagebox.showinfo("INFO EXAM", f"{data[1]}° {data[2]}"))