from ui import PasswordManagerUI
import customtkinter as ctk

def main():
    ctk.set_appearance_mode("System")
    ctk.set_default_color_theme("blue")
    app = PasswordManagerUI()
    app.mainloop()

if __name__ == "__main__":
    main()
