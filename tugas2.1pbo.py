class User:
    def __init__(self, first_name, last_name, username, email):
        self.first_name = first_name
        self.last_name = last_name
        self.username = username
        self.email = email
        self.login_attempts = 0  # jumlah percobaan login

    # menambah jumlah login attempts
    def increment_login_attempts(self):
        self.login_attempts += 1

    # mereset jumlah login attempts
    def reset_login_attempts(self):
        self.login_attempts = 0


# membuat instance user
user1 = User("Ahmad", "Rizki", "ahmadr", "ahmad@email.com")

# memanggil metode increment beberapa kali
user1.increment_login_attempts()



print("Jumlah percobaan login:", user1.login_attempts)

# mereset login attempts
user1.reset_login_attempts()

print("Jumlah percobaan login setelah reset:", user1.login_attempts)