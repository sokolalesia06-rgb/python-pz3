import hashlib


class User:
    def __init__(self, username, password, is_active=True):
        self.username = username
        self.password_hash = self._hash_password(password)
        self.is_active = is_active

    def _hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()

    def verify_password(self, password):
        return self.password_hash == self._hash_password(password)


class Administrator(User):
    def __init__(self, username, password, permissions=None):
        super().__init__(username, password)
        self.permissions = permissions if permissions else []


class RegularUser(User):
    def __init__(self, username, password, last_login=None):
        super().__init__(username, password)
        self.last_login = last_login


class GuestUser(User):
    def __init__(self, username="guest", password="guest"):
        super().__init__(username, password)
        self.is_active = False


class AccessControl:
    def __init__(self):
        self.users = {}  

    def add_user(self, user):
        self.users[user.username] = user

    def authenticate_user(self, username, password):
        user = self.users.get(username)
        if user and user.verify_password(password) and user.is_active:
            return user
        return None


if __name__ == "__main__":
    ac = AccessControl()
    ac.add_user(Administrator("admin", "12345"))
    ac.add_user(RegularUser("alex", "qwerty"))
    ac.add_user(GuestUser())

    login = ac.authenticate_user("alex", "qwerty")
    print("Вхід:", login.username if login else "Невдача")
