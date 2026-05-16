import tkinter as tk
from tkinter import messagebox
import re
import bcrypt
from app.formSkeleton.formSkelet import formSkeleton
from basedata import update_forgot_password

class forgotPassword(tk.Frame):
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
            "Email",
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
            newPassword = datos.get("New Password", "")
            reg = r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$#%])[A-Za-z\d@$#%]{6,20}$"

            pat = re.compile(reg)
            mat = re.search(pat, newPassword)
            
            if not mat:
                return False, "La contraseña debe tener minimo 8 caracteres, un signo, una minuscula y/o una mayuscula y/o un numero: \nEjemplo: fsaT15-685"
            if len(newPassword) < 7:
                return False, "La contraseña debe tener minimo 8 caracteres, un signo, una minuscula y/o una mayuscula y/o un numero: \nEjemplo: fsaT15-685"
            if newPassword != datos.get("Repeat New Password", ""):
                return False, "Las contraseñas son diferentes. \nIntente nuevamente."
            return True, "Datos Validados"

        def procesor_data(data):
            if dataValidation(data) == True:
                boolean, msj = main(data)
                if not boolean:
                    return messagebox.showerror("Error", msj)
                hashPassword = bcrypt.hashpw(data["New Password"].encode(), bcrypt.gensalt())
                data["New Password"] = hashPassword
                if update_forgot_password(data["Email"], data["New Password"]) == True:
                    self.controller.show_frame("loginEntry")
                else:
                    messagebox.showerror("Error", "Error al actualizar la contraseña.")
            else:
                messagebox.showerror("Error", "Complete todos los campos")

        self.form = formSkeleton(self, controller, title, labels, option, procesor_data)
        self.form.grid()