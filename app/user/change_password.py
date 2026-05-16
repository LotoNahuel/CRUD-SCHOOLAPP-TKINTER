import tkinter as tk
from tkinter import messagebox
import re
import bcrypt
from app.formSkeleton.formSkelet import formSkeleton
from app.session.logout import logout_user
from basedata import update_password
from app.search.search import user_data
# from session.session import session_user

class changePassword(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.grid_columnconfigure(0, weight=1)

        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)
        self.grid_rowconfigure(2, weight=1)
        self.grid_rowconfigure(3, weight=1)
        self.grid_rowconfigure(4, weight=1)
        self.grid_rowconfigure(5, weight=1)
        self.grid_rowconfigure(6, weight=9)

        self.controller = controller

        self.label = tk.Label(self, text="School App", font=("Arial", 16), fg="white", bg="#1A1818")
        self.label.grid(row=0, column=0, padx=50, ipady=10, sticky="w")

        
        title = "Change Password"
        labels = [
            "Current Password",
            "New Password",
            "Repeat New Password"
        ]
        option = []

        def dataValidation(value):
            c = 0
            for d in list(value.values()):
                if d == "":
                    c += 1
                    break
            if c != 0:
                return False
            else:
                return True

        def main(datos):
            ### VALIDAR CONTRASEÑA ###
            password = datos.get("Current Password", "")
            newPassword = datos.get("New Password", "")
            reg = r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$#%])[A-Za-z\d@$#%]{6,20}$"

            pat = re.compile(reg)
            mat = re.search(pat, password)
            
            if not mat:
                return False, "La contraseña debe tener minimo 8 caracteres, un signo, una minuscula y/o una mayuscula y/o un numero: \nEjemplo: fsaT15-685"
            if len(password) < 7:
                return False, "La contraseña debe tener minimo 8 caracteres, un signo, una minuscula y/o una mayuscula y/o un numero: \nEjemplo: fsaT15-685"
            if newPassword != datos.get("Repeat New Password", ""):
                return False, "Las contraseñas son diferentes. \nIntente nuevamente."
            return True, "Datos Validados"


        def procesor_data(data):
            if dataValidation(data) == True:
                boolean, msj = main(data)
                if not boolean:
                    return messagebox.showerror("Error", msj)
                user, db_password = self.auth()
                if bcrypt.checkpw(data["Current Password"].encode(), db_password):
                    hashPassword = bcrypt.hashpw(data["New Password"].encode(), bcrypt.gensalt())
                    data["New Password"] = hashPassword
                    if update_password(user, data["New Password"]) is True:
                        logout_user()
                        self.controller.show_frame("loginEntry")
                else:
                    messagebox.showerror("Error", "Error al actualizar la contraseña.")
            else:
                messagebox.showerror("Error", "Complete todos los campos")

        self.form = formSkeleton(self, controller, title, labels, option, procesor_data)
        self.form.grid()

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
            row=6,
            column=0,
            ipadx=10,
            ipady=10,
            padx=50,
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

    def auth(self):
        user = user_data()
        db_password = user["password"]
        user = user["id"]
        return user, db_password