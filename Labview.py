import time
import mysql.connector
import os

# === Datenbank-Verbindung herstellen ===
conn = mysql.connector.connect(
    host="localhost",          # oder IP, wenn DB nicht lokal läuft
    user="root",               # dein Benutzername
    password="MaRiAdB123",     # dein DB-Passwort
    database="teststand"       # deine Datenbank
)
cursor = conn.cursor()

print("Verbunden mit MariaDB.")

# === Datei-Name ===
filename = "tests.txt"

# Wir merken uns, wie weit wir die Datei schon gelesen haben
last_position = 0

while True:
    try:
        # Prüfen, ob die Datei existiert
        if os.path.exists(filename):
            with open(filename, "r", encoding="utf-8") as f:
                # an die letzte bekannte Position springen
                f.seek(last_position)
                
                # neue Zeilen lesen
                lines = f.readlines()
                
                # neue Position merken
                last_position = f.tell()
                
                # jede neue Zeile verarbeiten
                for line in lines:
                    line = line.strip()
                    if not line:
                        continue
                    
                    # Zeile z. B.: "2,009;19,718;81,697"
                    try:
                        # Leerzeichen entfernen und nach Semikolon splitten
                        werte_str = line.replace(" ", "").split(";")
                        if len(werte_str) != 3:
                            print("Ungültige Zeile (nicht 3 Werte):", line)
                            continue
                        
                        # Komma -> Punkt und float
                        zeit, temperatur, druck = [float(w.replace(",", ".")) for w in werte_str]
                
                        # In Datenbank schreiben
                        cursor.execute(
                            "INSERT INTO testdaten (zeit, temperatur, druck) VALUES (%s, %s, %s)",
                            (zeit, temperatur, druck)
                        )
                        print(f"Eingetragen: Zeit={zeit}s, Temperatur={temperatur}, Druck={druck}")
                    
                    except Exception as e:
                        print("Fehler beim Verarbeiten der Zeile:", line, e)
                
                # Änderungen speichern
                conn.commit()
        
        # 1 Sekunde warten, dann wieder prüfen
        time.sleep(1)
    
    except KeyboardInterrupt:
        print("Abbruch durch Benutzer.")
        break
    except Exception as e:
        print("Fehler:", e)
        time.sleep(5)

# Verbindung schließen
cursor.close()
conn.close()
