import tkinter as tk
from tkinter import ttk
from app.formSkeleton.clear_form import clear_form

color = "#1A1818"

class formSkeleton(tk.Frame):
    def __init__(self, parent, controller, title, labels, option, callback_send):
        super().__init__(parent)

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
        self.configure(bg=color)

        # self.url = url

        tk.Label(self, text=title, font=("Arial", 24), fg="white", bg=color).grid(
            row=0, column=0, pady=30, padx=50, ipady=10, columnspan=2
        )
        ttk.Separator(self, orient='horizontal').grid(row=0, column=0, columnspan=2, sticky="ews", padx=10, pady=30)
        
        def toggle_password(entry):
            if entry.cget('show') == '*':
                entry.config(show='')
            else:
                entry.config(show='*')

        self.entries = {}

        for i, label in enumerate(labels, start=1):

            tk.Label(self, text=label, font=("Arial", 15), fg="white", bg=color, justify="center").grid(
                row=i,
                column=0,
                ipadx=10,
                ipady=10,
                sticky="w"
            )

            if label == "Type User" or label == "Type Admin" or label == "Subject" or label == "Teacher Subject":
                selection_var = tk.StringVar()
                options = option

                style = ttk.Style()
                style.theme_use('clam')
                style.configure("Custom.TCombobox",
                                fieldbackground="black",
                                foreground="blue",
                                borderwith=5,
                                relief="raised")
                select = ttk.Combobox(self, values=options, textvariable=selection_var, state="readonly", width=38, font=("Arial", 10), justify="center", style="Custom.TCombobox")
                selection_var.set(options[0])
                select.grid(
                    row=i,
                    column=1,
                    ipadx=20,
                    ipady=10,
                    pady=5,
                    sticky="e"
                )
                self.entries[label] = selection_var
            
            elif label == "Password" or label == "Repeat Password" or label == "Current Password" or label == "New Password" or label == "Repeat New Password":
                entry = tk.Entry(self, font=("Arial", 10), show="*", width=31, borderwidth=5, relief="sunken", fg="white", bg="#363636", justify="left")
                entry.grid(
                    row=i,
                    column=1,
                    ipadx=20,
                    ipady=10,
                    pady=5,
                    sticky="w"
                )
                self.entries[label] = entry
                
                if label == "Password" or label == "Repeat Password" or label == "Current Password" or label == "New Password" or label == "Repeat New Password":
                    show_btn = tk.Button(self,
                        text="SHOW",
                        width=5,
                        borderwidth=5,
                        relief="raised",
                        font=("Arial", 10),
                        fg="white",
                        bg="gray",
                        justify="center",
                        command=lambda e=entry: toggle_password(e)
                    )
                    show_btn.grid(row=i, column=1, pady=10, ipady=5, sticky="e")
                
            else:
                entry = tk.Entry(self, font=("Arial", 10), width=40, borderwidth=5, relief="sunken", fg="white", bg="#363636", justify="left")
                entry.grid(
                    row=i,
                    column=1,
                    ipadx=20,
                    ipady=10,
                    pady=5,
                    sticky="e"
                )
                self.entries[label] = entry

        boton = tk.Button(
            self,
            text="SUBMIT",
            width=15,
            borderwidth=5,
            relief="raised",
            font=("Arial", 10),
            fg="white",
            bg="#0044C2",
            justify="center",
            command=lambda: callback_send(self.obtener_datos())
        )

        boton.grid(row=len(labels)+1, column=1, pady=10, ipady=5, sticky="e")

    ### SEND FORM DATA ###
    def obtener_datos(self):
        datos = {}
        for label, entry in self.entries.items():
            datos[label] = entry.get()
            try:
                if not datos["Type Admin"] or not datos["Type User"]:
                    entry.delete(0, "end")
            except Exception as e:
                print("Error desconocido: ", e)
        return datos