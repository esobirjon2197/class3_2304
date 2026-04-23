# 5. PasswordManager
class PasswordManager:
    def __init__(self, password):
        self.password = password

    def check_strength(self):
        print("Kuchli parol" if len(self.password) >= 6 else "Zaif parol")

    def change(self, new_password):
        self.password = new_password
        print("Parol o‘zgartirildi")


p = PasswordManager("123")
p.check_strength()
p.change("123456")
p.check_strength()


# 6. LibraryBook
class LibraryBook:
    def __init__(self, title, is_available=True):
        self.title = title
        self.is_available = is_available

    def borrow(self):
        if self.is_available:
            print("Kitob olindi")
            self.is_available = False
        else:
            print("Band")

    def return_book(self):
        self.is_available = True
        print("Kitob qaytarildi")


lb = LibraryBook("Python")
lb.borrow()
lb.borrow()
lb.return_book()
