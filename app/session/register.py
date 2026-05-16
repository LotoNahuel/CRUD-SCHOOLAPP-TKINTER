import tkinter as tk
from tkinter import messagebox
import re
from email_validator import validate_email, EmailNotValidError
import bcrypt
from app.formSkeleton.formSkelet import formSkeleton
from basedata import save_user


class registerEntry(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)

        ### COLUMN CONFIGURE ###
        self.grid_columnconfigure(0, weight=1)

        self.controller = controller
        
        title = "Register"
        labels = [
            "Name",
            "Last Name",
            "Type User",
            "Email",
            "Password",
            "Repeat Password"
        ]
        option = ["Student", "Teacher"]
        
        # booleano = False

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
            ### VALIDAR EMAIL ###
            email = datos.get("Email", "").strip()
            try:
                validate_email(email)
            except EmailNotValidError as e:
                print("Correo invalido:", str(e))
                return False, "Email invalido, verifique si esta bien escrito!!!"


            ### VALIDAR CONTRASEÑA ###
            password = datos.get("Password", "")
            repeatP = datos.get("Repeat Password", "")
            reg = r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$#%])[A-Za-z\d@$#%]{6,20}$"

            pat = re.compile(reg)
            mat = re.search(pat, password)
            
            if not mat:
                return False, "La contraseña debe tener minimo 8 caracteres, un signo, una minuscula y/o una mayuscula y/o un numero: \nEjemplo: fsaT15-685"
            if len(password) < 7:
                return False, "La contraseña debe tener minimo 8 caracteres, un signo, una minuscula y/o una mayuscula y/o un numero: \nEjemplo: fsaT15-685"
            if password != repeatP:
                return False, "Las contraseñas son diferentes. \nIntente nuevamente."
            return True, "Datos Validados"


        def procesor_data(data):
            if dataValidation(data) == True:
                # print(list(data.values()))
                boolean, msj = main(data)
                if not boolean:
                    return messagebox.showerror("Error", msj)
                password = data["Password"]
                hashPassword = bcrypt.hashpw(password.encode(), bcrypt.gensalt())

                data["Password"] = hashPassword
                if save_user(data) is True:
                    self.controller.show_frame("loginEntry")
                else:
                    messagebox.showerror("Error", "El email ya existe, intente con otro email.")
            else:
                messagebox.showerror("Error", "Complete todos los campos")

        self.form = formSkeleton(self, controller, title, labels, option, procesor_data)
        self.form.grid()

        ###BUTTON LOGIN###
        self.labelLog = tk.Label(
            self,
            text= "If you have a acount:",
            font=("Arial", 10),
            bg="#1A1818",
            fg="white",
            justify="center"
        )
        self.labelLog.grid(
            row=2,
            column=0,
            ipadx=10,
            ipady=10,
            padx=400,
            sticky="w"
        )
        self.buttonLog = tk.Button(
            self,
            text="LOGIN",
            width=15,
            borderwidth=5,
            relief="raised",
            font=("Arial", 10),
            fg="white",
            bg="green",
            justify="center",
            command=lambda: self.controller.show_frame("loginEntry")
        )
        self.buttonLog.grid(
            row=2,
            column=0,
            ipady=5,
            padx=550,
            sticky="w"
        )