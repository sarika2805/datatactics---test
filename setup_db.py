import sqlite3

# Erstellt oder verbindet die SQLite-Datenbankdatei
conn = sqlite3.connect("flights.db")
cursor = conn.cursor()

# Erstellt die Tabelle 'flights' mit allen Spalten aus der Aufgabenstellung
cursor.execute("""
CREATE TABLE IF NOT EXISTS flights (
    flight_id INTEGER PRIMARY KEY AUTOINCREMENT,
    flight_no TEXT NOT NULL,
    airline TEXT NOT NULL,
    flight_date TEXT NOT NULL,
    origin TEXT NOT NULL,
    destination TEXT NOT NULL,
    sched_dep TEXT,
    actual_dep TEXT,
    delay_min INTEGER,
    pax INTEGER,
    fuel_kg REAL
);
""")

conn.commit()
conn.close()

print("Tabelle 'flights' wurde erfolgreich in 'flights.db' angelegt!")