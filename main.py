import random
import string
import tkinter as tk
from tkinter import messagebox

class PasswordProtection:
    VOWELS = list("aeiouyAEIOUY")
    CONSONANTS = []
    for c in string.ascii_letters:
        if c not in VOWELS:
            CONSONANTS.append(c)
    DIGITS = list(string.digits)
    MIN_LENGTH = 12
    
    COMMON_PATTERNS = [
        "123", "234", "345", "456", "567", "678", "789", "890",
        "abc", "bcd", "cde", "def", "efg", "fgh", "ghi", "hij",
        "qwerty", "asdfgh", "zxcvbn", "qweasd", "password"
    ]

    @staticmethod
    def validate_password(pw: str):
        errors = []
        if not pw:
            errors.append("Пароль порожній.")
            return errors

        if len(pw) < PasswordProtection.MIN_LENGTH:
            errors.append(f"Мінімальна довжина пароля — {PasswordProtection.MIN_LENGTH} символів (зараз {len(pw)}).")

        if not pw.isalnum():
            errors.append("Пароль повинен містити тільки латинські літери та цифри (без пробілів і символів).")

        if not any(ch in PasswordProtection.VOWELS for ch in pw):
            errors.append("Пароль повинен містити принаймні одну голосну літеру.")

        if not any(ch in PasswordProtection.CONSONANTS for ch in pw):
            errors.append("Пароль повинен містити принаймні одну приголосну літеру.")

        if not any(ch.isdigit() for ch in pw):
            errors.append("Пароль повинен містити принаймні одну цифру.")
        
        for i in range(len(pw) - 2):
            if pw[i] == pw[i+1] == pw[i+2]:
                errors.append("Пароль не повинен містити 3 або більше однакових символів підряд.")
                break
    
        pw_lower = pw.lower()
        for pattern in PasswordProtection.COMMON_PATTERNS:
            if pattern in pw_lower:
                errors.append("Пароль містить очевидний шаблон або послідовність символів.")
                break
        
        for i in range(len(pw) - 2):
            if pw[i:i+3].isdigit():
                nums = [int(pw[i]), int(pw[i+1]), int(pw[i+2])]
                if nums[1] == nums[0] + 1 and nums[2] == nums[1] + 1:
                    errors.append("Пароль не повинен містити послідовні цифри (наприклад, 123, 456).")
                    break

        return errors

    @staticmethod
    def generate_password(length=MIN_LENGTH, seed=None):
        if length < PasswordProtection.MIN_LENGTH:
            length = PasswordProtection.MIN_LENGTH

        if seed is not None:
            random.seed(seed)

        pattern = ["vowel", "consonant", "consonant", "digit"]
        password_chars = []

        while len(password_chars) < length:
            for part in pattern:
                if part == "vowel":
                    password_chars.append(random.choice(PasswordProtection.VOWELS))
                elif part == "consonant":
                    password_chars.append(random.choice(PasswordProtection.CONSONANTS))
                elif part == "digit":
                    password_chars.append(random.choice(PasswordProtection.DIGITS))
                if len(password_chars) >= length:
                    break

        return "".join(password_chars[:length])

# UI
class PasswordApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Password Protection")
        self.root.geometry("400x360")
        self.root.resizable(False, False)

        tk.Label(root, text="Система парольного захисту", font=("Segoe UI", 14, "bold")).pack(pady=10)

        self.length_label = tk.Label(root, text="Довжина пароля:")
        self.length_label.pack()
        self.length_entry = tk.Entry(root, width=10, justify="center")
        self.length_entry.insert(0, "12")
        self.length_entry.pack()

        tk.Button(root, text="Згенерувати пароль", command=self.generate_password).pack(pady=5)

        self.password_box = tk.Entry(root, width=35, justify="center", font=("Consolas", 12))
        self.password_box.pack(pady=5)

        tk.Button(root, text="Скопіювати пароль", command=self.copy_to_clipboard).pack(pady=5)

        tk.Button(root, text="Перевірити пароль", command=self.validate_password).pack(pady=5)

        self.result_label = tk.Label(root, text="", wraplength=350, justify="left", fg="gray20")
        self.result_label.pack(pady=10)

    def generate_password(self):
        try:
            length = int(self.length_entry.get())
            if length < 12:
                messagebox.showerror("Помилка", "Довжина пароля повинна бути не менше 12 символів.")
                return
        except ValueError:
            messagebox.showerror("Помилка", "Введіть коректну довжину.")
            return

        pw = PasswordProtection.generate_password(length)
        self.password_box.delete(0, tk.END)
        self.password_box.insert(0, pw)
        self.result_label.config(text="Пароль успішно згенеровано ✅", fg="green")

    def copy_to_clipboard(self):
        pw = self.password_box.get()
        if not pw:
            messagebox.showwarning("Увага", "Немає пароля для копіювання.")
            return
        self.root.clipboard_clear()
        self.root.clipboard_append(pw)
        messagebox.showinfo("Скопійовано", "Пароль скопійовано у буфер обміну.")

    def validate_password(self):
        pw = self.password_box.get()
        errors = PasswordProtection.validate_password(pw)
        if not pw:
            messagebox.showwarning("Увага", "Введіть пароль для перевірки.")
            return
        if errors:
            self.result_label.config(
                text="❌ Пароль не проходить перевірку:\n" + "\n".join("• " + e for e in errors),
                fg="red"
            )
        else:
            self.result_label.config(text="✅ Пароль коректний згідно політики.", fg="green")


if __name__ == "__main__":
    root = tk.Tk()
    app = PasswordApp(root)
    root.mainloop()
