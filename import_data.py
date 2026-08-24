import csv
import sqlite3

conn = sqlite3.connect("flights.db")
cursor = conn.cursor()

inserted = 0
skipped = 0

with open("flights.csv", mode="r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        try:
            flight_no = row["flight_no"].strip()
            airline = row["airline"].strip()
            flight_date = row["flight_date"].strip()
            origin = row["origin"].strip()
            destination = row["destination"].strip()

            if not all([flight_no, airline, flight_date, origin, destination]):
                skipped += 1
                continue

            sched_dep = row["sched_dep"].strip() if row["sched_dep"] else None
            actual_dep = row["actual_dep"].strip() if row["actual_dep"] else None
            delay_min = int(row["delay_min"]) if row["delay_min"] else None
            pax = int(row["pax"]) if row["pax"] else None
            fuel_kg = float(row["fuel_kg"]) if row["fuel_kg"] else None

            cursor.execute(
                """
                INSERT INTO flights (
                    flight_no, airline, flight_date, origin, destination,
                    sched_dep, actual_dep, delay_min, pax, fuel_kg
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
                (
                    flight_no,
                    airline,
                    flight_date,
                    origin,
                    destination,
                    sched_dep,
                    actual_dep,
                    delay_min,
                    pax,
                    fuel_kg,
                ),
            )
            inserted += 1
        except (ValueError, KeyError):
            skipped += 1

conn.commit()
conn.close()

print(f"Fertig! Erfogreich: {inserted} | Übersprungen: {skipped}")