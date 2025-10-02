Requirements: 

    - soll aussehen wie bei LabView

    - Websockets und/oder TCP/IP-Server und -Clients

    - Webadresse als Wunschvorgabe

    - mit gut dokumentierter Sprache


Ideen:

Frontend:

    -mit HTML,Css,Javascript etc. 

    - ...

Backend:
    - mit Python

    - pyodbe um Verbindung zur SQL-Datenbank zu erstellen und Daten abzurufen

    - SQL-Datenbank: API erstellen, der Daten aus SQL abruft und in ein Format (z.B. JSO) an Frontend  sendet

    - ...


System, Installation & Anwendungen:

    - Empfehlenswert: *python -m venv .venv* im Termimal, um eine virtuelle Umgebung zu erstellen. *.venv\Scripts\activate* (Windows) oder *source .venv/bin/activate* (MacOS) zu aktivieren. Dann notwendige Packungen und Biblotheken installieren (z.B. fastapi, uvicorn, sqlalchemy...)

    -  *uvicorn app.main:app --reload*, um das App zu starten.

    - **http://127.0.0.1:8000** browsen. **http://127.0.0.1:8000/docs** für die dokumentierte Version (Swagger UI). Die HTTP Request Methods (mit endpoints) ausprobieren.

    - SQL-Datenbank: SQLite. Die Datei von *https://www.sqlite.org/download.html* herunterfahren, extrahieren und in PATH von Umgebungsvariablen hinzufügen (Windows)


Anleitung Websocket:
1.  *uvicorn app.main:app --reload*, um das App zu starten
2. Ctrl+shift+J um Browser Terminal zu öffnen und da eingeben:

let socket = new WebSocket("ws://127.0.0.1:8000/ws");
socket.onopen = () => console.log("WebSocket verbunden!");
socket.onmessage = (event) => console.log("Neue Sensordaten:", JSON.parse(event.data));
socket.onerror = (err) => console.log("WebSocket Fehler:", err);

dann muss Websocket verbunden! kommen

3. in einem neuen Terminal python dummydata.py laufen lassen 
4. Dummydaten werden im Browser Terminal automatisch angezeigt



TO DO:

    - WebSocket endpoint erstellen

    - Frontend

    - Verbindung zur SQLite über LabVIEW