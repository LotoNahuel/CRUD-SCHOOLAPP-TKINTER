import tkinter as tk
from tkinter import messagebox
from app.formSkeleton.formSkelet import formSkeleton
import smtplib
import ssl
from email.message import EmailMessage
from auth.generate_auth import email_token

class Popup(tk.Toplevel):
    def __init__(self, parent, token, controller):
        super().__init__(parent, bg="#1A1818", padx=300, pady=150, borderwidth=2, relief="raised", highlightthickness=2, highlightbackground="white", highlightcolor="white")

        self.token = token
        self.bool = False

        title = "Verify Token"
        labels = [
            "Token"
        ]
        option = []

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)
        self.grid_rowconfigure(2, weight=1)

        def verify_data(data):
            if data["Token"]:
                if data["Token"] == token:
                    self.bool = True
                    return self.destroy()
                else:
                    messagebox.showerror("Error", "El Token no coincide. \nIntente Nuevamente")
            else:
                messagebox.showerror("Error", "Complete todos los campos!!!")

        self.form = formSkeleton(self, controller, title, labels, option, verify_data)
        self.form.grid()


class forgotPass(tk.Frame):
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
        
        title = "Verify Email"
        labels = [
            "Email"
        ]
        option = []

        def token_validation(email):
            smtp_port = 465
            smtp_server = "smtp.gmail.com"
            remitente = "nahueldelregio.com@gmail.com"
            password = "hhutcaylkcigymaf"
            destinatario = f"{email}"
            token = f"{email_token()}"

            mensaje = EmailMessage()
            mensaje['Subject'] = "Token de validacion"
            mensaje['From'] = remitente
            mensaje['To'] = destinatario
            mensaje.set_content(f"Tu TOKEN de verificacion de Identidad es: {token} \nNo compartas este TOKEN con nadie")

            contexto = ssl.create_default_context()

            try:
                with smtplib.SMTP_SSL(smtp_server, smtp_port, context=contexto) as servidor:
                    servidor.login(remitente, password)
                    servidor.send_message(mensaje)
                    print("Correo Enviado exitosamente")
                return token, True
            except Exception as e:
                print(f"Error: {e}")

        def procesor_data(data):
            if data["Email"] != "":
                token, bool = token_validation(data["Email"])
                if token and bool == True:
                    popup = Popup(self, token, controller)
                    self.wait_window(popup)
                    if popup.bool:
                        self.controller.show_frame('forgotPassword')
            else:
                messagebox.showerror("Error", "Complete todos los campos!!!")
            

        self.form = formSkeleton(self, controller, title, labels, option, procesor_data)
        self.form.grid()