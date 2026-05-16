from tkinter import messagebox
from app.search.search import user_data
from basedata import subjectTeacher
from basedata import inscriptions

def get_data(id_subject, user_id):
    data = {
        "id_subject": f"{id_subject}",
        "user_id": f"{user_id}"
    }
    if inscription(data) is not False:
        return True
    return False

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
            
def inscription(datos):
    if dataValidation(datos) is not False:
        if user_data()['role'] == "Teacher":
            if subjectTeacher(datos) is not False:
                messagebox.showinfo("SUCCESS", "Inscripcion completa")
                return True
            else:
                messagebox.showerror("ERROR", "Erro al completar la inscription!!! \nIntente nuevamente en unos segundos.")
                return False
        else:
            if inscriptions(datos) is not False:
                messagebox.showinfo("SUCCESS", "Inscripcion completa")
                return True
            else:
                messagebox.showerror("ERROR", "Erro al completar la inscription!!! \nIntente nuevamente en unos segundos.")
                return False
    else:
        messagebox.showerror("ERROR", "ERROR AL VERIFICAR LOS DATOS!!! \nIntenta nuevamente en unos segundos.")
        return False