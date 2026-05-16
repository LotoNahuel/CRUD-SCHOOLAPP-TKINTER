import sqlite3

###                  ###
###   CONECTION DB   ###
###                  ###
def get_connection():
    connection = sqlite3.connect("crud-desktop.bd")
    connection.execute("PRAGMA foreign_keys = ON")
    return connection

###               ###
### REGISTER USER ###
###               ###
def save_user(data):
    with get_connection() as conection:
        cursor = conection.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                firstName TEXT NOT NULL,
                lastName TEXT NOT NULL,
                typeUser TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password BLOB NOT NULL
            )
        ''')

        try:
            cursor.execute("INSERT INTO users (firstName, lastName, typeUser, email, password) VALUES (?, ?, ?, ?, ?)",
                        (data["Name"], data["Last Name"], data["Type User"], data["Email"], data["Password"]))
            
            import bcrypt

            password = "1234"

            hash_password = bcrypt.hashpw(password.encode(), bcrypt.gensalt())

            print("Hash:", hash_password)

            print("Check inmediato:",
                bcrypt.checkpw(password.encode(), hash_password))
            conection.commit()
            print(f"USUARIO {data["Name"]} registrado correctamente.")
            return True

        except sqlite3.IntegrityError:
            print("El usuario ya existe (email duplicado).")
            return False
        
        finally:
            cursor.close()


###                 ###
### UPDATE PASSWORD ###
###                 ###
def update_password(user_id, new_password):
    with get_connection() as conection:
        cursor = conection.cursor()
        try:
            cursor.execute("UPDATE users SET password = ? WHERE id = ?",
                (new_password, user_id))
            conection.commit()
            print("Contraseña actualizada correctamente.")
            return True
        except sqlite3.IntegrityError:
            return False
        finally:
            cursor.close()

###                        ###
### UPDATE FORGOT PASSWORD ###
###                        ###
def update_forgot_password(email_user, new_password):
    with get_connection() as conection:
        cursor = conection.cursor()
        try:
            cursor.execute("UPDATE users SET password = ? WHERE email = ?",
                (new_password, email_user))
            conection.commit()
            print("Contraseña actualizada correctamente.")
            return True
        except sqlite3.IntegrityError:
            return False
        finally:
            cursor.close()

###              ###
### UPDATE EMAIL ###
###              ###
def update_email(user_id, new_email):
    with get_connection() as conection:
        cursor = conection.cursor()
        try:
            cursor.execute("UPDATE users SET email = ? WHERE id = ?",
                           (new_email, user_id))
            conection.commit()
            print("Email actualizado correctamente.")
            return True
        except sqlite3.IntegrityError:
            return False
        finally:
            cursor.close()

###                   ###
### CREATE SUPER USER ###
###                   ###
def super_user(data):
    with get_connection() as conection:
        cursor = conection.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS super_user (
                id_admin INTEGER PRIMARY KEY AUTOINCREMENT,
                id_teacher TEXT NOT NULL,
                type_admin TEXT NOT NULL,
                       
                FOREIGN KEY (id_teacher) REFERENCES users(id) ON DELETE CASCADE
                
                UNIQUE (id_teacher)
            )
        ''')

        try:
            cursor.execute("INSERT INTO super_user (id_teacher, type_admin) VALUES (?, ?)",
                           (data["Name"], data["Type Admin"]))
            conection.commit()
            return True
        except sqlite3.IntegrityError:
            return False
        finally:
            cursor.close()


###                 ###
### CREATE SUBJECTS ###
###                 ###
def subjects(data):
    with get_connection() as conection:

        cursor = conection.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS subject (
                id_subject INTEGER PRIMARY KEY AUTOINCREMENT,
                grade INTEGER NOT NULL,
                name TEXT NOT NULL,
            )
        ''')

        try:
            cursor.execute("INSERT INTO subject (grade, name) VALUES (?, ?)",
                           (data["Grade"], data["Name"]))
            conection.commit()
            print(f"MATERIA DE {data["Grade"]} - {data["Name"]} creada correctamente.")
            return True
        
        except sqlite3.IntegrityError:
            print("La materia no se pudo crear")
            return False
        
        finally:
            cursor.close()


###              ###
### INSCRIPTIONS ###
###              ###
def inscriptions(data):
    with get_connection() as conection:
        cursor = conection.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS subjects_students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                id_student INTEGER NOT NULL,
                id_subject INTEGER NOT NULL,

                FOREIGN KEY (id_student) REFERENCES users(id) ON DELETE CASCADE,
                FOREIGN KEY (id_subject) REFERENCES subject(id_subject) ON DELETE CASCADE
                        
                UNIQUE (id_student, id_subject)
            )
        ''')

        try:
            cursor.execute("INSERT INTO subjects_students (id_student, id_subject) VALUES (?,?)",
                           (data["user_id"], data["id_subject"]))
            conection.commit()
            return True
        except sqlite3.IntegrityError:
            print("EL USUARIO YA ESTA ASIGNADO A ESTA MATERIA")
            return False
        finally:
            cursor.close()

###                  ###
### TEACHER SUBJECTS ###
###                  ###
def subjectTeacher(data):
    with get_connection() as conection:
        cursor = conection.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS subjects_teachers (
                id INTEGER PRIMARY KEY AUTOINCREMENT, 
                id_teacher INTEGER NOT NULL,
                id_subject INTEGER NOT NULL,
                       
                FOREIGN KEY (id_teacher) REFERENCES users(id) ON DELETE CASCADE,
                FOREIGN KEY (id_subject) REFERENCES subject(id_subject) ON DELETE CASCADE
            )
        ''')

        try:
            cursor.execute("INSERT INTO subjects_teachers (id_teacher, id_subject) VALUES (?,?)",
                           (data["user_id"], data["id_subject"]))
            conection.commit()
            return True
        except sqlite3.IntegrityError:
            return False
        finally:
            cursor.close()

# subjectTeacher(data={"id_teacher": "2" , "id_subject": "16"})

def projects(data):
    from datetime import datetime

    with get_connection() as conection:
        cursor = conection.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS projects (
                id_project INTEGER PRIMARY KEY AUTOINCREMENT,
                id_subject INTEGER NOT NULL,
                tittle TEXT NOT NULL,
                description TEXT NOT NULL,
                created_at TEXT NOT NULL,
                expires_at TEXT NOT NULL,
                       
                FOREIGN KEY (id_subject) REFERENCES subjects(id_subject)
            )
        ''')

        try:
            create = datetime.now()
            cursor.execute("INSERT INTO projects (id_subject, tittle, description, created_at, expires_at) VALUES(?,?,?,?)",
                           (data["subject"], data["tittle"], data["description"], create, data["expires"]))
            conection.commit()
            return True
        except sqlite3.IntegrityError:
            return False
        finally:
            cursor.close()

def projectDeliveries(data):
    from datetime import datetime

    with get_connection() as conection:
        cursor = conection.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS project_deliveries (
                id_delivery INTEGER PRIMARY KEY AUTOINCREMENT,
                id_project INTEGER NOT NULL,
                id_student INTEGER NOT NULL,
                file TEXT NOT NULL,
                date_delivery TEXT NOT NULL,
                note REAL,

                FOREIGN KEY (id_project) REFERENCES projects(id_project) ON DELETE CASCADE,
                FOREIGN KEY (id_student) REFERENCES users(id) ON DELETE CASCADE

                UNIQUE (id_project, id_student) 
            )
        ''')

        try:
            now = datetime.now()
            cursor.execute("INSERT INTO project_deliveries (id_project, id_student, file, date_delivery, note) VALUES (?,?,?,?,?)",
                           (data["id_project"], data["id_student"], data["file"], now, data["note"]))
            conection.commit()
            return True
        except sqlite3.IntegrityError:
            return False
        finally:
            cursor.close()

def examsFunction(data):
    from datetime import datetime
    with get_connection() as conection:
        cursor = conection.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS exams (
                id_exam INTEGER PRIMARY KEY AUTOINCREMENT,
                id_subject INTEGER NOT NULL,
                created_at TEXT NOT NULL,
                expires_at TEXT NOT NULL,
                       
                FOREIGN KEY (id_subject) REFERENCES subjects(id_subject) ON DELETE CASCADE
            )
        ''')

        try:
            now = datetime.now()
            cursor.execute("INSERT INTO exams (id_subject, created_at, expires_at) VALUES (?,?,?)",
                            (data["id_subject"], now, data["expires_at"]))
            conection.commit()
            return True
        except sqlite3.IntegrityError:
            return False
        finally:
            cursor.close()

def examResults(data):
    with get_connection() as conection:
        cursor = conection.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS exam_results (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                id_exam INTEGER NOT NULL,
                id_student INTEGER NOT NULL,
                note REAL,
                
                FOREIGN KEY (id_exam) REFERENCES exams(id_exam) ON DELETE CASCADE,
                FOREIGN KEY (id_student) REFERENCES users(id) ON DELETE CASCADE
            )
        ''')

        try:
            cursor.execute("INSERT INTO exam_results (id_exam, id_student, note) VALUES (?,?,?)",
                           (data["id_exam"], data["id_student"], data["note"]))
            conection.commit()
            return True
        except sqlite3.IntegrityError:
            return False
        finally:
            cursor.close()

###
### SAVE LOGIN ###
###
def save_login(user_id):
    from datetime import datetime, timedelta
    from auth.generate_auth import generate_token

    with get_connection() as conection:
        cursor = conection.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS sessions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                device_id TEXT NOT NULL,
                ip TEXT NOT NULL,
                token_hash TEXT NOT NULL UNIQUE,
                created_at TEXT NOT NULL,
                expires_at TEXT NOT NULL,
                
                FOREIGN KEY (user_id) REFERENCES users(id)
            )
        ''')

        try:
            now = datetime.now()
            expires = now + timedelta(days=7)
            hashed_token, device_id, ip = generate_token()
            cursor.execute("INSERT INTO sessions (user_id, device_id, ip, token_hash, created_at, expires_at) VALUES (?,?,?,?,?,?)",
                        (user_id, device_id, ip, hashed_token, now, expires))
            # print(f"Sesión guardada para el usuario ID {user_id}.")
            # print(f"Token hash: {hashed_token}, Device ID: {device_id}, IP: {ip}, Expires at: {expires}")
            
        except sqlite3.IntegrityError:
            print("No se pudo guardar la sesion")

        finally:
            conection.commit()
            cursor.close()

###
### LOGIN ###
###
def login_user(email_user, password_user):
    import bcrypt

    with get_connection() as conection:
        cursor = conection.cursor()
        cursor.execute("SELECT id, password FROM users WHERE email = ?",
                    (email_user,))
        user = cursor.fetchone()

        if user:
            user_id, stored_hash = user
            if isinstance(stored_hash, str):
                stored_hash = stored_hash.encode()

            if bcrypt.checkpw(password_user.encode(), stored_hash):
                save_login(user_id)
                return True, user_id
            
        cursor.close()
        return False, None
###
### VERIFY SESSION ###
###
def verify_session(hashed_token):
    with get_connection() as conection:
        cursor = conection.cursor()
        cursor.execute("SELECT user_id, token_hash, expires_at FROM sessions WHERE token_hash = ?",
                    (hashed_token,))
        result = cursor.fetchone()
        cursor.close()
        return result

###
### LOGOUT ###
### 
def session_logout(hashed_token):
    with get_connection() as conection:
        cursor = conection.cursor()
        try:
            cursor.execute("DELETE FROM sessions WHERE token_hash = ?",
                        (hashed_token,))
            conection.commit()
            return True
        except Exception as e:
            print("Error al eliminar la Session: ", e)
            return None
        finally:
            cursor.close()

###
### OTHER FUNCTIONS ###
###
### USER DATA ###
###
def data_user(id_user):
    with get_connection() as conection:
        cursor = conection.cursor()
        try:
            cursor.execute("SELECT * FROM users WHERE id = ?",
                        (id_user,))
            data = cursor.fetchone()
            return data
        except sqlite3.IntegrityError as e:
            print("Error al obtener los datos del usuario: ", e)
            return None
        finally:
            cursor.close()

###              ###
### SEARCH ADMIN ###
###              ###
def data_admin(user_id):
    with get_connection() as conection:
        cursor = conection.cursor()
        try:
            cursor.execute("SELECT * FROM super_user WHERE id_teacher = ?",
                        (user_id,))
            data = cursor.fetchone()
            return data
        except sqlite3.IntegrityError as e:
            print("Error al obtener los datos del super user: ", e)
            return None
        finally:
            cursor.close()

### SEARCH SUBJECTS ###
def data_subjects():
    with get_connection() as conection:
        cursor = conection.cursor()
        try:
            cursor.execute("SELECT * FROM subject")
            data = cursor.fetchall()
            return data
        except sqlite3.IntegrityError as e:
            print("Error al obtener los datos de las materias: ", e)
            return None
        finally:
            cursor.close()

### SEARCH TEACHER SUBJECTS ###
def data_teacher_subject():
    with get_connection()as conection:
        cursor = conection.cursor()
        cursor.row_factory = sqlite3.Row
        try:
            cursor.execute("SELECT * FROM subjects_teachers")
            rows = cursor.fetchall()
            data = [dict(row) for row in rows]
            return data
        except sqlite3.IntegrityError as e:
            print("Error al obtener los datos de los profesores adjuntos a la materia: ", e)
            return None
        finally:
            cursor.close()

### SEARCH STUDENT SUBJECTS ###
def data_student_subject():
    with get_connection()as conection:
        cursor = conection.cursor()
        cursor.row_factory = sqlite3.Row
        try:
            cursor.execute("SELECT * FROM subjects_students")
            rows = cursor.fetchall()
            data = [dict(row) for row in rows]
            return data
        except sqlite3.IntegrityError as e:
            print("Error al obtener los datos de los estudiantes adjuntos a las materias: ", e)
            return None
        finally:
            cursor.close()

### ELIMINAR SESIONES EXPIRADAS ###
def expire_sessions():
    with get_connection() as conection:
        try:
            cursor = conection.cursor()
            cursor.execute("DELETE FROM sessions WHERE expires_at < datetime('now')")
            conection.commit()
        except Exception as e:
            print("Error al eliminar las sesiones expiradas: ", e)
        finally:
            cursor.close()

expire_sessions()