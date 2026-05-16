import tkinter as tk
from tkinter import messagebox
from app.formSkeleton.formSkelet import formSkeleton
from session.session import session_user
from app.session.logout import logout_user
from basedata import super_user

class createAdmin(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)

        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_columnconfigure(2, weight=1)

        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)
        self.grid_rowconfigure(2, weight=1)
        self.grid_rowconfigure(3, weight=1)
        self.grid_rowconfigure(4, weight=1)
        self.grid_rowconfigure(5, weight=1)
        self.grid_rowconfigure(6, weight=9)
        self.controller = controller

        self.label = tk.Label(self, text="School App", font=("Arial", 16), fg="white", bg="#1A1818",)
        self.label.grid(row=0, column=0, padx=50, pady=10, sticky="w")

        tittle = "Select Option"
        labels = [
            "Type Admin",
        ]
        option = ["Director", "Preceptor"]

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


        def procesor_data(data):
            if dataValidation(data) == True:
                print(list(data.values()))
                print(data)
                value = {"Name": f"{session_user.user_id}", f"{list(data.keys())[0]}": f"{list(data.values())[0]}"}
                print(value)
                if super_user(value) is True:
                    self.controller.show_frame("profileApp")
                else:
                    messagebox.showerror("Error", "Al parecer hubo un error al crear el admin, intente nuevamente.")
            else:
                messagebox.showerror("Error", "Complete todos los campos")

        self.form = formSkeleton(self, controller, tittle, labels, option, procesor_data)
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

    def button_logout(self):
        if logout_user() is not None:
            self.controller.show_frame("registerEntry")
            messagebox.showinfo("Logout", "Has cerrado sesión exitosamente.")
        else:
            messagebox.showerror("Error", "Error al cerrar sesión. Intente nuevamente.")