import hashlib
import base64
from cryptography.fernet import Fernet

def generate_key(password):
    sha = hashlib.sha256(password.encode()).digest()
    return base64.urlsafe_b64encode(sha)

def encrypt_data(data, password):
    key = generate_key(password)
    cipher = Fernet(key)

    encrypted = cipher.encrypt(data)
    hash_value = hashlib.sha256(data).hexdigest()

    return encrypted + b'||HASH||' + hash_value.encode()

def decrypt_data(encrypted_data, password):
    key = generate_key(password)
    cipher = Fernet(key)

    if b'||HASH||' not in encrypted_data:
        raise ValueError("Invalid or Corrupted Data!")

    try:
        encrypted, received_hash = encrypted_data.split(b'||HASH||')
        decrypted = cipher.decrypt(encrypted)

        current_hash = hashlib.sha256(decrypted).hexdigest()

        if current_hash != received_hash.decode():
            raise ValueError("Integrity Check Failed!")

        return decrypted

    except Exception:
        raise ValueError("Wrong Password or Corrupted Data!")