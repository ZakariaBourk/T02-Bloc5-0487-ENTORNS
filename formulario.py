import tkinter as tk
from tkinter import messagebox
import re


class Validator:
    @staticmethod
    def not_empty(value):
        return value.strip() != ""

    @staticmethod
    def is_valid_email(value):
        pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
        return re.match(pattern, value)

    @staticmethod
    def is_valid_phone(value):
        return value.isdigit() and len(value) == 9


class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Formulari d'Exemple")
        self.root.geometry("500x320")

        # Contenidors
        frame_left = tk.LabelFrame(root, padx=10, pady=10)
        frame_left.pack(side="left", fill="both", expand=True, padx=10, pady=10)

        frame_right = tk.LabelFrame(root, padx=10, pady=10)
        frame_right.pack(side="right", fill="both", expand=True, padx=10, pady=10)

        # Variables
        self.nom = tk.StringVar()
        self.cognoms = tk.StringVar()
        self.email = tk.StringVar()
        self.telefon = tk.StringVar()

        titulo_font = ("Arial", 11, "bold")

        # Dades personals
        tk.Label(frame_left, text="Dades Personals", font=titulo_font).pack(anchor="w", pady=(0, 5))

        tk.Label(frame_left, text="Nom:").pack(anchor="w")
        tk.Entry(frame_left, textvariable=self.nom).pack(fill="x")

        tk.Label(frame_left, text="Cognoms:").pack(anchor="w", pady=(5, 0))
        tk.Entry(frame_left, textvariable=self.cognoms).pack(fill="x")

        # Dades de contacte
        tk.Label(frame_left, text="Dades de Contacte", font=titulo_font).pack(anchor="w", pady=(10, 5))

        tk.Label(frame_left, text="Email:").pack(anchor="w")
        tk.Entry(frame_left, textvariable=self.email).pack(fill="x")

        tk.Label(frame_left, text="Telèfon:").pack(anchor="w", pady=(5, 0))
        tk.Entry(frame_left, textvariable=self.telefon).pack(fill="x")

        # Botons
        btn_frame = tk.Frame(frame_left)
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="Guardar", command=self.guardar, width=10).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Netejar", command=self.netejar, width=10).pack(side="left", padx=5)

        # Informació addicional
        tk.Label(frame_right, text="Informació Addicional", font=titulo_font).pack(anchor="w")

        self.info = tk.Text(frame_right, width=25, height=12)
        self.info.pack()

    def guardar(self):
        if not Validator.not_empty(self.nom.get()):
            messagebox.showerror("Error", "Nom buit")
            return
        if not Validator.not_empty(self.cognoms.get()):
            messagebox.showerror("Error", "Cognoms buit")
            return

        if not Validator.is_valid_email(self.email.get()):
            messagebox.showerror("Error", "Email no vàlid")
            return

        if not Validator.is_valid_phone(self.telefon.get()):
            messagebox.showerror("Error", "Telèfon ha de tenir 9 dígits")
            return
        
        info_text = (
            f"Dades guardades:\n"
            f"Nom: {self.nom.get()}\n"
            f"Cognoms: {self.cognoms.get()}\n"
            f"Email: {self.email.get()}\n"
            f"Telèfon: {self.telefon.get()}"
        )

        # 👇 Mostrarlo en el popup
        messagebox.showinfo("Informació", info_text)

    def netejar(self):
        self.nom.set("")
        self.cognoms.set("")
        self.email.set("")
        self.telefon.set("")
        self.info.delete("1.0", tk.END)


if __name__ == "__main__":
    root = tk.Tk()
    App(root)
    root.mainloop()