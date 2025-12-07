import tkinter as tk
import random
import string

def generate_password():
    length = int(length_entry.get())
    chars = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(chars) for _ in range(length))
    result_label.config(text=f"كلمة المرور: {password}")

def copy_password():
    root.clipboard_clear()
    root.clipboard_append(result_label.cget("text"))
    status_label.config(text="تم النسخ!")

root = tk.Tk()
root.title("مدير كلمات المرور")
root.geometry("400x250")
root.configure(bg="lightyellow")

tk.Label(root, text="طول كلمة المرور:", font=("Arial", 12)).pack(pady=10)
length_entry = tk.Entry(root, font=("Arial", 12), width=10)
length_entry.insert(0, "12")
length_entry.pack()

tk.Button(root, text="توليد كلمة مرور", command=generate_password, 
          bg="darkgreen", fg="white", font=("Arial", 12)).pack(pady=20)

result_label = tk.Label(root, text="اضغط توليد أولاً", font=("Arial", 14), 
                        bg="lightyellow", fg="blue")
result_label.pack(pady=10)

tk.Button(root, text="نسخ كلمة المرور", command=copy_password, 
          bg="orange", fg="white", font=("Arial", 12)).pack(pady=5)

status_label = tk.Label(root, text="", font=("Arial", 10), fg="green")
status_label.pack()

root.mainloop()