from basedata import session_logout
import json
import hashlib
import os

def logout_user():
    if os.path.exists("auth/session.json"):
        try:
            with open("auth/session.json", "r") as f:
                session_token = json.load(f)
                token = session_token.get("token")
                token_hashed = hashlib.sha256(token.encode()).hexdigest()
            bool = session_logout(token_hashed)
            if bool is not None:
                os.remove("auth/session.json")
                return True
        except Exception as e:
            print("Error al Cerrar Sesion: ", e)
            return None
    else:
        print("No se encontró el archivo de sesión.")
        return None