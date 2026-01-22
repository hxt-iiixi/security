import hashlib
import json
import secrets
import os

class PasswordManager:
    def __init__(self, storage_file='passwords.json'):
        self.storage_file = storage_file
        self.users = self._load_users()

    def _load_users(self):
        try:
            with open(self.storage_file, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            return {}

    def _save_users(self):
        with open(self.storage_file, 'w') as f:
            json.dump(self.users, f, indent=4)

    def hash_password(self, password, salt=None):
        if salt is None:
            salt = secrets.token_hex(16)
        hashed = hashlib.sha256((salt + password).encode()).hexdigest()
        return hashed, salt

    def verify_password(self, password, stored_hash, salt):
        check_hash, _ = self.hash_password(password, salt)
        return check_hash == stored_hash

    def add_user(self, username, password, role='user'):
        if username in self.users:
            raise ValueError("User already exists")
        hashed, salt = self.hash_password(password)
        self.users[username] = {
            "hash": hashed,
            "salt": salt,
            "role": role
        }
        self._save_users()

    def authenticate(self, username, password):
        user = self.users.get(username)
        if not user:
            return False, None
        if self.verify_password(password, user["hash"], user["salt"]):
            return True, user["role"]
        return False, None

    def change_password(self, username, old_password, new_password):
        success, _ = self.authenticate(username, old_password)
        if not success:
            raise ValueError("Old password incorrect")
        new_hash, new_salt = self.hash_password(new_password)
        self.users[username]["hash"] = new_hash
        self.users[username]["salt"] = new_salt
        self._save_users()
