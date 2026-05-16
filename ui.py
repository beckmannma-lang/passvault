import customtkinter as ctk
import pyperclip
from storage import Storage
from tkinter import messagebox

class PasswordManagerUI(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Sicherer Passwort Manager")
        self.geometry("700x550")
        
        self.storage = Storage()
        self.setup_login_ui()

    def setup_login_ui(self):
        self.clear_window()
        
        self.main_container = ctk.CTkFrame(self)
        self.main_container.place(relx=0.5, rely=0.5, anchor="center")

        self.label = ctk.CTkLabel(self.main_container, text="Master Passwort eingeben", font=("Arial", 20))
        self.label.pack(pady=20, padx=20)

        self.password_entry = ctk.CTkEntry(self.main_container, show="*", width=300)
        self.password_entry.pack(pady=10, padx=20)
        self.password_entry.bind("<Return>", lambda e: self.login())

        if not self.storage.exists():
            btn_text = "Erstellen & Einloggen"
            self.label.configure(text="Neues Master Passwort erstellen")
        else:
            btn_text = "Einloggen"

        self.login_button = ctk.CTkButton(self.main_container, text=btn_text, command=self.login)
        self.login_button.pack(pady=20, padx=20)

    def login(self):
        password = self.password_entry.get()
        if not password:
            messagebox.showerror("Fehler", "Passwort darf nicht leer sein!")
            return

        if not self.storage.exists():
            self.storage.initialize(password)
            self.setup_main_ui()
        else:
            if self.storage.load(password):
                self.setup_main_ui()
            else:
                messagebox.showerror("Fehler", "Falsches Master Passwort!")

    def setup_main_ui(self):
        self.clear_window()

        # Title
        ctk.CTkLabel(self, text="Passwort Tresor", font=("Arial", 24, "bold")).pack(pady=10)

        # Header Frame
        header = ctk.CTkFrame(self)
        header.pack(fill="x", padx=20, pady=(10, 0))
        
        ctk.CTkLabel(header, text="Dienst", width=150, font=("Arial", 12, "bold")).grid(row=0, column=0, padx=5, pady=5)
        ctk.CTkLabel(header, text="Nutzername", width=150, font=("Arial", 12, "bold")).grid(row=0, column=1, padx=5, pady=5)
        ctk.CTkLabel(header, text="Aktionen", width=250, font=("Arial", 12, "bold")).grid(row=0, column=2, padx=5, pady=5)

        # Scrollable Frame for entries
        self.scroll_frame = ctk.CTkScrollableFrame(self, width=650, height=300)
        self.scroll_frame.pack(padx=20, pady=10, fill="both", expand=True)

        self.refresh_entries()

        # Add new entry section
        add_label = ctk.CTkLabel(self, text="Neuen Eintrag hinzufügen", font=("Arial", 14, "bold"))
        add_label.pack(pady=(10, 0))

        add_frame = ctk.CTkFrame(self)
        add_frame.pack(fill="x", padx=20, pady=10)

        self.service_entry = ctk.CTkEntry(add_frame, placeholder_text="Dienst", width=140)
        self.service_entry.grid(row=0, column=0, padx=5, pady=10)

        self.user_entry = ctk.CTkEntry(add_frame, placeholder_text="Nutzername", width=140)
        self.user_entry.grid(row=0, column=1, padx=5, pady=10)

        self.pw_entry = ctk.CTkEntry(add_frame, placeholder_text="Passwort", show="*", width=140)
        self.pw_entry.grid(row=0, column=2, padx=5, pady=10)

        add_btn = ctk.CTkButton(add_frame, text="Hinzufügen", width=100, command=self.add_entry)
        add_btn.grid(row=0, column=3, padx=5, pady=10)

    def refresh_entries(self):
        for widget in self.scroll_frame.winfo_children():
            widget.destroy()

        entries = self.storage.get_entries()
        for i, entry in enumerate(entries):
            row_frame = ctk.CTkFrame(self.scroll_frame)
            row_frame.pack(fill="x", pady=2, padx=5)

            ctk.CTkLabel(row_frame, text=entry["service"], width=150).grid(row=0, column=0, padx=5)
            ctk.CTkLabel(row_frame, text=entry["username"], width=150).grid(row=0, column=1, padx=5)

            copy_btn = ctk.CTkButton(row_frame, text="Kopieren", width=100, 
                                    command=lambda p=entry["password"]: self.copy_to_clipboard(p))
            copy_btn.grid(row=0, column=2, padx=5, pady=5)

            del_btn = ctk.CTkButton(row_frame, text="Löschen", width=100, fg_color="#E74C3C", hover_color="#C0392B",
                                   command=lambda idx=i: self.delete_entry(idx))
            del_btn.grid(row=0, column=3, padx=5, pady=5)

    def add_entry(self):
        service = self.service_entry.get()
        user = self.user_entry.get()
        pw = self.pw_entry.get()

        if service and user and pw:
            self.storage.add_entry(service, user, pw)
            self.service_entry.delete(0, 'end')
            self.user_entry.delete(0, 'end')
            self.pw_entry.delete(0, 'end')
            self.refresh_entries()
        else:
            messagebox.showwarning("Warnung", "Bitte alle Felder ausfüllen!")

    def delete_entry(self, index):
        if messagebox.askyesno("Löschen", "Möchten Sie diesen Eintrag wirklich löschen?"):
            self.storage.delete_entry(index)
            self.refresh_entries()

    def copy_to_clipboard(self, text):
        pyperclip.copy(text)
        # We don't want a blocking popup for every copy, maybe a label update or just the action
        # For now, a small message box is okay as requested "Ein-Klick-Kopie"
        messagebox.showinfo("Kopiert", "Passwort wurde in die Zwischenablage kopiert.")

    def clear_window(self):
        for widget in self.winfo_children():
            widget.destroy()

if __name__ == "__main__":
    ctk.set_appearance_mode("System")
    ctk.set_default_color_theme("blue")
    app = PasswordManagerUI()
    app.mainloop()
