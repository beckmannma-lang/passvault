# GitHub Setup für PassVault

Dieses Repository ist bereit, zu GitHub hochgeladen zu werden. Folgen Sie diesen Schritten:

## Schritt 1: Repository auf GitHub erstellen

1. Gehen Sie zu [github.com/new](https://github.com/new)
2. Erstellen Sie ein neues Repository mit dem Namen `passvault` oder `password-manager`
3. Wählen Sie "Public" (damit andere die App finden können)
4. **Nicht** "Initialize this repository with" auswählen
5. Klicken Sie auf "Create repository"

## Schritt 2: Remote hinzufügen und pushen

Führen Sie diese Befehle im Terminal aus:

```bash
cd /Volumes/Daten/Manus/Projekte/PasswortManager

# Remote hinzufügen (ersetzen Sie USERNAME mit Ihrem GitHub-Benutzernamen)
git remote add origin https://github.com/USERNAME/passvault.git

# Branch umbenennen (falls nötig)
git branch -M main

# Zum GitHub pushen
git push -u origin main
```

## Schritt 3: Release erstellen (für Downloads)

1. Gehen Sie zu Ihrem GitHub-Repository
2. Klicken Sie auf "Releases" (rechts oben)
3. Klicken Sie auf "Create a new release"
4. Geben Sie einen Tag ein: `v1.0.0`
5. Titel: `PassVault v1.0.0 - Initial Release`
6. Beschreibung: Kopieren Sie den Inhalt aus README.md
7. Klicken Sie auf "Publish release"

## Schritt 4: Website aktualisieren

Sobald das Repository online ist, aktualisieren Sie die Download-Links auf der Website:

- Download-Button: `https://github.com/USERNAME/passvault/releases/latest`
- GitHub-Button: `https://github.com/USERNAME/passvault`

Ersetzen Sie `USERNAME` mit Ihrem GitHub-Benutzernamen.

## Installation für Benutzer

Benutzer können die App dann so installieren:

```bash
# Repository klonen
git clone https://github.com/USERNAME/passvault.git
cd passvault

# Abhängigkeiten installieren
pip3 install customtkinter pyperclip cryptography

# App starten
python3 main.py
```

Oder von der Releases-Seite herunterladen, wenn Sie ein Installer-Paket erstellen.
