import platform
import secrets
import json
import hashlib
import socket

def generate_token():

    token = secrets.token_hex(32)
    device_info = platform.node()
    ip = socket.gethostbyname(socket.gethostname())

    with open("auth/session.json", "w") as f:
        json.dump({"token": token}, f)

    hashed_token = hashlib.sha256(token.encode()).hexdigest()
    
    return hashed_token, device_info, ip

def email_token():
    token = secrets.token_hex(4)
    return token