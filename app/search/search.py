from session.session import session_user
from basedata import data_user
from basedata import data_admin
from basedata import data_subjects
from basedata import data_teacher_subject
from basedata import data_student_subject

def user_data():
    # print("user_id:", getattr(session_user, "user_id", None))
    try:
        if hasattr(session_user, "user_id") and session_user.user_id is not None:
            user = data_user(session_user.user_id)
            if user:
                return {
                    "id": user[0],
                    "name": user[1],
                    "last_name": user[2],
                    "role": user[3],
                    "email": user[4],
                    "password": user[5]
                }
            return None
    except Exception as e:
        print("Error al obtener los datos del usuario: ", e)
        return None
    
def admin_data():
    try:
        if hasattr(session_user, "user_id") and session_user.user_id is not None:
            admin = data_admin(session_user.user_id)
            if admin:
                return {
                    "id": admin[0],
                    "id_admin": admin[1],
                    "type_admin": admin[2]
                }
            return None
    except Exception as e:
        print("Error al obtener los datos del admin: ", e)
        return None
    
def search_subject():
    try:
        data = data_subjects()
        return data
    except Exception as e:
        print("Error al obtener los datos de las materias: ", e)
        return None           

def teachSubj_data():
    try:
        teachSubj = data_teacher_subject()
        if teachSubj:
            return teachSubj
        return None
    except Exception as e:
        print("Error al obtener los datos de profesores en las materias: ", e)
        return None
    
def studentSubj_data():
    try:
        studentSubj = data_student_subject()
        if studentSubj:
            return studentSubj
        return None
    except Exception as e:
        print("Error al obtenter los datos de estudiantes en las materias: ", e)
        return None