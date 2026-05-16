import json
import os
import base64
import crypto_utils

class Storage:
    def __init__(self, filename="passwords.enc"):
        self.filename = filename
        self.data = {"salt": None, "entries": []}
        self.key = None

    def exists(self):
        return os.path.exists(self.filename)

    def load(self, master_password):
        if not self.exists():
            return False
        
        try:
            with open(self.filename, "r") as f:
                stored_data = json.load(f)
                
            salt = base64.b64decode(stored_data["salt"])
            key, _ = crypto_utils.generate_key(master_password, salt)
            
            # Verify key by trying to decrypt a test string if entries exist
            # Or just set it and let decryption fail later if password was wrong
            self.key = key
            self.data = stored_data
            
            # Simple validation: if there are entries, try to decrypt the first one
            if self.data["entries"]:
                crypto_utils.decrypt(self.data["entries"][0]["password"], self.key)
                
            return True
        except Exception:
            self.key = None
            return False

    def initialize(self, master_password):
        key, salt = crypto_utils.generate_key(master_password)
        self.key = key
        self.data = {
            "salt": base64.b64encode(salt).decode(),
            "entries": []
        }
        self.save()

    def save(self):
        with open(self.filename, "w") as f:
            json.dump(self.data, f, indent=4)

    def add_entry(self, service, username, password):
        if not self.key: return
        encrypted_pw = crypto_utils.encrypt(password, self.key)
        self.data["entries"].append({
            "service": service,
            "username": username,
            "password": encrypted_pw
        })
        self.save()

    def get_entries(self):
        if not self.key: return []
        entries = []
        for entry in self.data["entries"]:
            try:
                decrypted_pw = crypto_utils.decrypt(entry["password"], self.key)
                entries.append({
                    "service": entry["service"],
                    "username": entry["username"],
                    "password": decrypted_pw
                })
            except Exception:
                continue
        return entries

    def delete_entry(self, index):
        if 0 <= index < len(self.data["entries"]):
            del self.data["entries"][index]
            self.save()
            return True
        return False
