import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from app.search.search import user_data, admin_data
from app.session.logout import logout_user

class profileApp(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.grid_columnconfigure(0, weight=2)
        self.grid_columnconfigure(1, weight=1)
        self.grid_columnconfigure(2, weight=1)
        # self.grid_columnconfigure(3, weight=1)

        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)
        self.grid_rowconfigure(2, weight=1)
        self.grid_rowconfigure(3, weight=1)
        self.grid_rowconfigure(4, weight=1)
        self.grid_rowconfigure(5, weight=1)
        self.grid_rowconfigure(6, weight=9)
        self.controller = controller

        self.label_welcome = tk.Label(self, text="School App", font=("Arial", 20), fg="white", bg="#1A1818")
        self.label_welcome.grid(row="0", column="0", padx=50, ipady=10, sticky="w")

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
            command=lambda: self.controller.show_frame("indexApp")
        )
        self.button_back.grid(
            row=6,
            column=0,
            ipadx=10,
            ipady=10,
            padx=50,
            sticky="w"
        )
        self.button_admin = tk.Button(
            self,
            text="ADMIN",
            width=8,
            borderwidth=5,
            relief="raised",
            font=("Arial", 10),
            fg="white",
            bg="blue",
            justify="center",
            command=lambda: self.controller.show_frame("createAdmin")
        )
        self.button_admin.grid(
            row=6,
            column=0,
            ipadx=10,
            ipady=10,
            padx=155,
            sticky="w"
        )
        self.button_inscription = tk.Button(
            self,
            text="Inscription",
            width=8,
            borderwidth=5,
            relief="raised",
            font=("Arial", 10),
            fg="white",
            bg="blue",
            justify="center",
            command=lambda: self.controller.show_frame("SelectSubTeacher")
        )
        self.button_inscription.grid(
            row=6,
            column=1,
            ipadx=10,
            ipady=10,
            padx=155,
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

        ###
        ### LABELS TEXT ###
        ###
        tk.Label(
            self,
            text="NAME",
            font=("Arial", 14),
            fg="white",
            bg="#1A1818",
            # relief="sunken",
            # width=20,
            height=2
        ).grid(
            row=1,
            column=0,
            ipadx=200,
            padx=50,
            pady=10,
            sticky="w"
        )
        tk.Label(
            self,
            text="LAST NAME",
            font=("Arial", 14),
            fg="white",
            bg="#1A1818",
            # relief="sunken",
            # width=20,
            height=2
        ).grid(
            row=2,
            column=0,
            ipadx=200,
            padx=50,
            pady=10,
            sticky="w"
        )
        tk.Label(
            self,
            text="TYPE USER",
            font=("Arial", 14),
            fg="white",
            bg="#1A1818",
            # relief="sunken",
            # width=20,
            height=2
        ).grid(
            row=3,
            column=0,
            ipadx=200,
            padx=50,
            pady=10,
            sticky="w"
        )
        tk.Label(
            self,
            text="EMAIL",
            font=("Arial", 14),
            fg="white",
            bg="#1A1818",
            # relief="sunken",
            # width=20,
            height=2
        ).grid(
            row=4,
            column=0,
            ipadx=200,
            padx=50,
            pady=10,
            sticky="w"
        )
        tk.Label(
            self,
            text="PASSWORD",
            font=("Arial", 14),
            fg="white",
            bg="#1A1818",
            # width=20,
            height=2
        ).grid(
            row=5,
            column=0,
            ipadx=200,
            padx=50,
            pady=10,
            sticky="w"
        )

        ###
        ### SEPARATE LINE ###
        ###
        ttk.Separator(self, orient='horizontal').grid(row=1, column=0, columnspan=2, sticky="ews", padx=50, pady=10)
        ttk.Separator(self, orient='horizontal').grid(row=2, column=0, columnspan=2, sticky="ews", padx=50, pady=10)
        ttk.Separator(self, orient='horizontal').grid(row=3, column=0, columnspan=2, sticky="ews", padx=50, pady=10)
        ttk.Separator(self, orient='horizontal').grid(row=4, column=0, columnspan=2, sticky="ews", padx=50, pady=10)
        ttk.Separator(self, orient='horizontal').grid(row=5, column=0, columnspan=2, sticky="ews", padx=50, pady=10)
        ttk.Separator(self, orient='vertical').grid(row=1, column=0, rowspan=5, sticky="ens", padx=50, pady=10)

        ###
        ###DATA USER###
        ###
        self.name_user = tk.Label(
            self,
            text="",
            font=("Arial", 14),
            fg="white",
            bg="#1A1818",
            # width=20,
            height=2,
            # relief="sunken"
        )
        self.name_user.grid(
            row=1,
            column=1,
            pady=10,
            sticky="w"
        )
        self.last_name = tk.Label(
            self,
            text="",
            font=("Arial", 14),
            fg="white",
            bg="#1A1818",
            # width=20,
            height=2,
            # relief="sunken"
        )
        self.last_name.grid(
            row=2,
            column=1,
            pady=10,
            sticky="w"
        )
        self.type_user = tk.Label(
            self,
            text="",
            font=("Arial", 14),
            fg="white",
            bg="#1A1818",
            # width=20,
            height=2,
            # relief="sunken"
        )
        self.type_user.grid(
            row=3,
            column=1,
            pady=10,
            sticky="wn"
        )
        self.email_user = tk.Label(
            self,
            text="",
            font=("Arial", 14),
            fg="white",
            bg="#1A1818",
            # width=20,
            height=1,
            # relief="sunken"
        )
        self.email_user.grid(
            row=4,
            column=1,
            pady=0,
            sticky="wn"
        )
        self.button_editEmial = tk.Button(
            self,
            text="EDIT",
            font=("Arial", 14),
            fg="white",
            borderwidth=5,
            bg="green",
            height=1,
            command=lambda: controller.show_frame("changeEmail")
        )
        self.button_editEmial.grid(
            row=4,
            column=1,
            pady=20,
            sticky="ws"
        )
        self.password = tk.Button(
            self,
            text="CHANGE PASSWORD",
            font=("Arial", 14),
            fg="white",
            bg="green",
            # width=20,
            borderwidth=5,
            height=2,
            command=lambda: controller.show_frame("changePassword")
        )
        self.password.grid(
            row=5,
            column=1,
            pady=10,
            sticky="w"
        )

        # self.form = formSkeleton(self, controller, title, list_labels, lambda data: None)
        # self.form.grid()

    def view_data(self):
        try:
            user = user_data()
            admin = admin_data()
            # print(self.grid_size())
            self.name_user.config(text=f"{user['name']}")
            self.last_name.config(text=f"{user['last_name']}")
            if user['role'] == "Teacher":
                if admin is not None:
                    self.type_user.config(text=f"-{admin['type_admin']}\n-{user['role']}")
                else:
                    self.type_user.config(text=f"-None\n-{user['role']}")
            else:
                self.type_user.config(text=f"{user['role']}")
            email = user['email']
            start = 3
            end = email.find("@") - 1
            replace = "*" * end
            email = email[:start] + replace + email[end:]
            self.email_user.config(text=f"{email}")
        except Exception as e:
            print("Error al obtener los datos: ", e)

    def edit_admin(self):
        user = user_data()
        admin = admin_data()
        if user["role"] == "Student" or admin is not None:
            self.button_admin.grid_forget()

    def button_logout(self):
        if logout_user() is not None:
            self.controller.show_frame("registerEntry")
            messagebox.showinfo("Logout", "Has cerrado sesión exitosamente.")
        else:
            messagebox.showerror("Error", "Error al cerrar sesión. Intente nuevamente.")