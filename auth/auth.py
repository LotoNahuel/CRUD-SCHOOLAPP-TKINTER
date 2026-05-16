from datetime import datetime
import hashlib
import json
from basedata import verify_session, session_logout
# from session.session import session_user
import os


def valid_session():
    if os.path.exists("auth/session.json"):
        with open("auth/session.json", "r") as f:
            session_data = json.load(f)
            token = session_data.get("token")
        token_hashed = hashlib.sha256(token.encode()).hexdigest()
        try:
            session = verify_session(token_hashed)
            if session:
                user_id, token_hash, expires_at = session
            else:
                return None
        except Exception as e:
            print("Error al verificar la sesión:", e)
            return None
        
        if not session:
            return None

        if token_hash != token_hashed:
            return None
        
        if datetime.now() > datetime.fromisoformat(expires_at):
            session_logout(token_hashed)
            return "Session Expired"
        
        if user_id is not None:
            return user_id
    return None