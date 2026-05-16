import tkinter as tk
from tkinter import messagebox
from app.session.register import registerEntry
from app.session.login import loginEntry
from app.session.changePassw import forgotPassword
from app.session.forgot_passw import forgotPass
from app.user.userProfile import profileApp
from app.user.admin_create import createAdmin
from app.user.change_password import changePassword
from app.user.change_email import changeEmail
from app.user.teacher.selectSubT import SelectSubTeacher
from app.subject.index import indexSubject
from app.index import indexApp
from auth.auth import valid_session
from session.session import session_user

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.geometry("1280x720")
        self.title("SCHOOL APP")

        self.shared_data = {}

        self.container = tk.Frame(self, bg="#1A1818")
        # self.container.pack(expand=True)
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)
        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(0, weight=1)
        self.container.grid(row=0, column=0, sticky="nsew")
        self.frames = {}
        
        user_id = valid_session()
        if user_id is not None:
            session_user.login(user_id)

        for page in (
            registerEntry,
            loginEntry,
            forgotPassword,
            forgotPass,
            indexApp,
            profileApp,
            createAdmin,
            changePassword,
            changeEmail,
            SelectSubTeacher,
            indexSubject
        ):
            frame = page(self.container, self)
            frame.configure(bg="#1A1818")
            self.frames[page.__name__] = frame
            frame.grid(row=0, column=0, sticky="nsew")
        
        
        if user_id is not None:
            self.show_frame("indexApp")
        elif user_id == "Session Expired":
            messagebox.showinfo("Session Expired. LOGIN AGAIN.")
            self.show_frame("loginEntry")
        else:
            self.show_frame("registerEntry")
        
        self.configure(bg="#1A1818")
    
    def show_frame(self, pagina):
        frame = self.frames[pagina]
        # if hasattr(frame, "on_show"):
        #     frame.on_show()
        if hasattr(frame, "update_user_id"):
            frame.update_user_id()
        if hasattr(frame, "view_data"):
            frame.view_data()
        if hasattr(frame, "edit_admin"):
            frame.edit_admin()
        if hasattr(frame, "auth"):
            frame.auth()
        if hasattr(frame, "data_email"):
            frame.data_email()
        if hasattr(frame, "clear_form"):
            frame.clear_form()
        if hasattr(frame, "projects_data"):
            frame.projects_data()
        if hasattr(frame, "button_proj"):
            frame.button_proj()
        if hasattr(frame, "button_exam"):
            frame.button_exam()
        if hasattr(frame, "exams_data"):
            frame.exams_data()
        if hasattr(frame, "teacher_id"):
            frame.teacher_id()
        frame.tkraise()

app = App()
app.mainloop()