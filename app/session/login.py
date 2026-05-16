import tkinter as tk
from tkinter import messagebox
from app.formSkeleton.formSkelet import formSkeleton
from session.session import session_user
from basedata import login_user

class loginEntry(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)

        ### COLUMN CONFIGURE ###
        self.grid_columnconfigure(0, weight=1)
        
        ### ROW CONFIGURE ###
        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)
        self.grid_rowconfigure(2, weight=1)
        self.grid_rowconfigure(3, weight=1)
        self.grid_rowconfigure(4, weight=1)
        self.grid_rowconfigure(5, weight=9)

        self.controller = controller

        self.label = tk.Label(self, text="If you forgot your password. \nPress the button:", font=("Arial", 16), fg="white", bg="#1A1818", justify="left")
        self.label.grid(
            row=2, column=0, ipadx=5, padx=420, sticky="w"
        )
        self.buttonForgot = tk.Button(
            self,
            text="Forgot",
            width=15,
            borderwidth=5,
            relief="raised",
            font=("Arial", 10),
            fg="white",
            bg="red",
            justify="center",
            command=lambda: self.controller.show_frame("forgotPass")
        )
        self.buttonForgot.grid(
            row=3,
            column=0,
            ipady=5,
            # pady=250,
            padx=450,
            sticky="w"
        )

        title = "LOGIN"
        labels = [
            "Email",
            "Password"
        ]
        option = "Null"

        def dataValidation(value):
            c = 0
            for d in list(value.values()):
                if d == "":
                    c += 1
                    break
            if c != 0:
                return False, "Complete todos los campos"
            else:
                return True, "Ok"

        def cpu_data(data):
            boolean, msj = dataValidation(data)
            if not boolean:
                return messagebox.showerror("Error", msj)
            is_logged_in, user_id = login_user(data["Email"], data["Password"])
            print(is_logged_in, user_id)
            if is_logged_in:
                session_user.login(user_id)
                self.controller.show_frame("indexApp")
            else:
                messagebox.showerror("Error", "El email y/o contraseña son incorrectos!!! \nIntente nuevamente.")
            
        form = formSkeleton(self, controller, title, labels, option, cpu_data)
        form.grid(row=1, column=0)