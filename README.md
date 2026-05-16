# Sicherer Passwort Manager

Ein lokaler Passwortmanager mit starker Verschlüsselung und benutzerfreundlicher Oberfläche.

## Funktionen
- **Verschlüsselter Speicher**: Alle Passwörter werden mit AES (Fernet) verschlüsselt gespeichert.
- **PBKDF2 Schlüsselableitung**: Das Master-Passwort wird sicher in einen kryptografischen Schlüssel umgewandelt.
- **Ein-Klick-Kopie**: Passwörter können mit einem Klick in die Zwischenablage kopiert werden.
- **Lokale Speicherung**: Keine Daten verlassen jemals Ihren Computer.

## Installation & Start
1. Stellen Sie sicher, dass Python installiert ist.
2. Installieren Sie die Abhängigkeiten:
   ```bash
   pip install customtkinter pyperclip cryptography
   ```
3. Starten Sie die Anwendung:
   ```bash
   python main.py
   ```

## Sicherheitshinweis
Verlieren Sie Ihr Master-Passwort nicht! Da die Daten verschlüsselt sind, gibt es keine Möglichkeit zur Wiederherstellung ohne das korrekte Passwort.
