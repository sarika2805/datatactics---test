import sqlite3

conn = sqlite3.connect("flights.db")
cursor = conn.cursor()

# 1. Alle Flüge von Lufthansa (LH) abrufen
print("--- Lufthansa Flüge ---")
cursor.execute("SELECT * FROM flights WHERE airline = 'Lufthansa'")
for row in cursor.fetchall():
    print(row)

# 2. Durchschnittliche Verspätung berechnen
print("\n--- Durchschnittliche Verspätung (Minuten) ---")
cursor.execute("SELECT AVG(delay_min) FROM flights WHERE delay_min IS NOT NULL")
avg_delay = cursor.fetchone()[0]
print(f"Durchschnitt: {avg_delay} Minuten")

# 3. Flug mit der höchsten Passagierzahl (pax)
print("\n--- Flug mit den meisten Passagieren ---")
cursor.execute("SELECT * FROM flights ORDER BY pax DESC LIMIT 1")
print(cursor.fetchone())

conn.close()