import tkinter as tk
from tkinter import messagebox
from email_validator import validate_email, EmailNotValidError
import bcrypt
from app.formSkeleton.formSkelet import formSkeleton
from app.session.logout import logout_user
from app.search.search import user_data
from basedata import update_email

class changeEmail(tk.Frame):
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

        ###                  ###
        ###      TITTLE      ###
        ###                  ###
        self.label_welcome = tk.Label(self, text="School App", font=("Arial", 20), fg="white", bg="#1A1818")
        self.label_welcome.grid(row="0", column="0", padx=50, ipady=10, sticky="w")

        title = "Edit Email"
        labels = [
            "New Email",
            "Current Password"
        ]
        option = []

        ###                          ###
        ### VALIDAR CAMPOS NO VACIOS ###
        ###                          ###
        def dataValidation(datos):
            c = 0
            for d in list(datos.values()):
                if d == "":
                    c += 1
                    break
            if c != 0:
                return False
            else:
                return True

        
        def email_password_validator(datos, db_email, db_password):
            ###               ###
            ### VALIDAR EMAIL ###
            ###               ###
            email = datos.get("New Email", "").strip()
            if datos["New Email"] != db_email:
                try:
                    validate_email(email)
                except EmailNotValidError as e:
                    print("Correo invalido:", str(e))
                    return False, "Email invalido, verifique si esta bien escrito!!!"
            else:
                return False, "Inserte un email diferente al actual"

            ###                  ###
            ### VALIDAR PASSWORD ###
            ###                  ###
            if not bcrypt.checkpw(datos["Current Password"].encode(), db_password):
                return False, "Las contraseñas no coinciden."
            return True, "Valido"
        
        ###               ###
        ### PROCESAR DATA ###
        ###               ###
        def procesor_data(data):
            if dataValidation(data) == True:
                user, db_email, db_password = self.data_email()
                boolean, msj = email_password_validator(data, db_email, db_password)
                if not boolean:
                    return messagebox.showerror("Error", msj)
                if update_email(user, data["New Email"]) is True:
                    self.controller.show_frame("profileApp")
                else:
                    messagebox.showerror("Error", "Error al actualizar el correo electronico")
            else:
                messagebox.showerror("Error", "Complete todos los campos")


        ###                      ###
        ###      FORMULARIO      ###
        ###                      ###
        self.form = formSkeleton(self, controller, title, labels, option, procesor_data)
        self.form.grid()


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

    ###                 ###
    ### EXTRAER DATA DB ###
    ###                 ###
    def data_email(self):
        user = user_data()
        db_password = user["password"]
        db_email = user["email"]
        user = user["id"]
        return user, db_email, db_password
    