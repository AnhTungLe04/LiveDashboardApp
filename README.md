# Live-Dashboard für Versuchsstanddaten

## Projektübersicht

Dieses Projekt ist ein webbasiertes Live-Dashboard, das Messdaten (z.B. Temperatur, Druck) aus einer SQLite-Datenbank in Echtzeit visualisiert. Die Daten werden per WebSocket an das Frontend übertragen. Die Anwendung besteht aus einem Python-Backend (FastAPI) und einem HTML/JavaScript-Frontend.

---

## Features

- **Live-Datenanzeige:** Sensorwerte werden in Echtzeit im Browser angezeigt.
- **WebSocket-Unterstützung:** Für schnelle, bidirektionale Kommunikation zwischen Backend und Frontend.
- **Datenbankanbindung:** Speicherung und Abruf von Messdaten über SQLite.
- **Frontend:** Übersichtliches Dashboard mit Diagrammen (Chart.js).
- **Backend:** REST-API und WebSocket-Server mit FastAPI.

---

## Systemvoraussetzungen & Installation

1. **Virtuelle Umgebung erstellen und aktivieren:**
   ```sh
   python -m venv .venv
   # Windows:
   .venv\Scripts\activate
   # Mac/Linux:
   source .venv/bin/activate
   ```

2. **Abhängigkeiten installieren:**
   ```sh
   pip install fastapi uvicorn websockets sqlalchemy
   ```

3. **Projektstruktur:**
   ```
   iob-project/
   ├── app/
   │   ├── main.py
   │   ├── labVIEW/
   │   │   ├── Labview.py
   │   │   └── tests.txt
   ├── database/
   │   └── versuchsstand.db
   ├── frontend/
   │   └── index.html
   ├── README.md
   └── ...
   ```

4. **Datenbank:**  
   SQLite wird automatisch erstellt. Database einsehen und bearbeiten:
   ```sh
   sqlite3 database/versuchsstand.db
   ```

---

## Anwendung starten

1. **Backend starten:**
   ```sh
   uvicorn app.main:app --reload
   ```
   bzw. #python -m uvicorn app.main:app --host 0.0.0.0 --reload

2. **Frontend öffnen:**  
   Besuche [http://127.0.0.1:8000](http://127.0.0.1:8000).

3. **Swagger UI (API-Dokumentation):**  
   [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

---

## WebSocket Live-Daten

### Verbindung herstellen

Öffne die Browser-Konsole (`F12` oder `Ctrl+Shift+J` → Tab "Konsole") und gib ein:

```js
let socket = new WebSocket("ws://127.0.0.1:8000/ws");
socket.onopen = () => console.log("WebSocket verbunden!");
socket.onmessage = (event) => console.log("Neue Sensordaten:", JSON.parse(event.data));
socket.onerror = (err) => console.log("WebSocket Fehler:", err);
```

Wenn die Verbindung steht, erscheinen neue Sensordaten automatisch in der Konsole.

---

## Daten simulieren

Um Testdaten zu erzeugen, führe in einem neuen Terminal aus:

```sh
python app/labVIEW/Labview.py
```

Öffne die Datei `labview.vi` mit LabVIEW. Füge den Pfad von tests.txt hinzu und dann drücke Start. Die Daten werden dann alle paar Sekunden gesendet und in `tests.txt` gespeichert.

Die Datei `tests.txt` wird überwacht und neue Zeilen werden automatisch an das Backend gesendet.

---

## Endpunkte (API)

- **POST /data/**  
  Neue Sensordaten senden (JSON).

- **GET /data/?fields=Temperatur&fields=Druck**  
  Sensordaten abrufen (mit Feld-Auswahl).

- **WebSocket /ws**  
  Live-Datenstream.

---

## Hinweise

- Die WebSocket-Endpunkte werden nicht in Swagger UI angezeigt (OpenAPI unterstützt keine WebSockets).
- Die Messdaten werden aus LabVIEW exportiert als `.txt` (z.B. `tests.txt`).
- Die Datenbank kann mit SQLite-Tools oder direkt per Python/SQL gelöscht oder bearbeitet werden.

---

## Weiterführende Ideen

- Benutzerverwaltung und Authentifizierung
- Erweiterte Visualisierung (mehr Diagrammtypen)
- Unterstützung für weitere Datenquellen (z.B. MySQL/MariaDB)
- Historische Datenanalyse