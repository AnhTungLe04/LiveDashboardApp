import time
import mysql.connector
import os
import requests
from datetime import datetime

# # === Datenbank-Verbindung herstellen ===
# conn = mysql.connector.connect(
#     host="localhost",          # oder IP, wenn DB nicht lokal läuft
#     user="root",               # dein Benutzername
#     password="MaRiAdB123",     # dein DB-Passwort
#     database="teststand"       # deine Datenbank
# )

# cursor = conn.cursor()

# print("Verbunden mit MariaDB.")



# === FastAPI-Endpunkt ===
API_URL = "http://localhost:8000/data/"

# === Datei-Name ===
# filename = "tests.txt"
filename = "/mnt/c/Users/magda/OneDrive/Desktop/Uni/4.Semester/SEP/Projekt/tests.txt"

print("Script gestartet!")
print(f"Suche nach Datei: {filename}")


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
                
                        # # In Datenbank schreiben
                        # cursor.execute(
                        #     "INSERT INTO testdaten (zeit, temperatur, druck) VALUES (%s, %s, %s)",
                        #     (zeit, temperatur, druck)
                        # )
                        # print(f"Eingetragen: Zeit={zeit}s, Temperatur={temperatur}, Druck={druck}")

                         # Timestamp erstellen
                        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                        
                        # Daten über API senden
                        payload = {
                            "timestamp": timestamp,
                            "temperatur": temperatur,
                            "druck": druck
                        }
                        
                        response = requests.post(API_URL, json=payload, timeout=5)
                        
                        if response.status_code == 200:
                            print(f"✓ Gesendet: Zeit={zeit}s, Temp={temperatur}°C, Druck={druck}bar")
                        else:
                            print(f"✗ Fehler beim Senden: {response.status_code} - {response.text}")
                        
                    except requests.exceptions.RequestException as e:
                            print(f"✗ API-Verbindungsfehler: {e}")
                    except Exception as e:
                            print("Fehler beim Verarbeiten der Zeile:", line, e)
        
                
                # # Änderungen speichern
                # conn.commit()
        
        # 1 Sekunde warten, dann wieder prüfen
        time.sleep(1)
    
    except KeyboardInterrupt:
        print("Abbruch durch Benutzer.")
        break
    except Exception as e:
        print("Fehler:", e)
        time.sleep(5)

# # Verbindung schließen
# cursor.close()
# conn.close()
