import mysql.connector
import csv
import os

# --- 1. Connect to MySQL ---
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Yunan.12",
    database="citydb"
)
cursor = conn.cursor()

# --- 2. Load citizens.csv ---
csv_file = os.path.join("data", "citizens.csv")
with open(csv_file, newline='', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        cursor.execute("""
            INSERT INTO citizens (first_name, last_name, gender, date_of_birth, email, phone)
            VALUES (%s, %s, %s, %s, %s, %s)
        """, (
            row['first_name'],
            row['last_name'],
            row['gender'],
            row['date_of_birth'],
            row['email'],
            row['phone']
        ))
conn.commit()

# --- 3. Load addresses.csv ---
csv_file = os.path.join("data", "addresses.csv")
with open(csv_file, newline='', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        cursor.execute("""
            INSERT INTO addresses (citizen_id, street, city, state, postal_code, latitude, longitude)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """, (
            row['citizen_id'],
            row['street'],
            row['city'],
            row['state'],
            row['postal_code'],
            row['latitude'],
            row['longitude']
        ))
conn.commit()

# --- 4. Load events.csv ---
csv_file = os.path.join("data", "events.csv")
with open(csv_file, newline='', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        cursor.execute("""
            INSERT INTO events (name, start_datetime, end_datetime, address_id, description)
            VALUES (%s, %s, %s, %s, %s)
        """, (
            row['name'],
            row['start_datetime'],
            row['end_datetime'],
            row['address_id'],
            row['description']
        ))
conn.commit()

# --- 5. Load facilities.csv ---
csv_file = os.path.join("data", "facilities.csv")
with open(csv_file, newline='', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        cursor.execute("""
            INSERT INTO facilities (name, facility_type, address_id, phone)
            VALUES (%s, %s, %s, %s)
        """, (
            row['name'],
            row['facility_type'],
            row['address_id'],
            row['phone']
        ))
conn.commit()

# --- 6. Load routes.csv ---
csv_file = os.path.join("data", "routes.csv")
with open(csv_file, newline='', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        cursor.execute("""
            INSERT INTO routes (name, transport_type, active)
            VALUES (%s, %s, %s)
        """, (
            row['name'],
            row['transport_type'],
            row['active']
        ))
conn.commit()

# --- 7. Load stops.csv ---
csv_file = os.path.join("data", "stops.csv")
with open(csv_file, newline='', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        cursor.execute("""
            INSERT INTO stops (name, latitude, longitude)
            VALUES (%s, %s, %s)
        """, (
            row['name'],
            row['latitude'],
            row['longitude']
        ))
conn.commit()

# --- 8. Load route_stops.csv ---
csv_file = os.path.join("data", "route_stops.csv")
with open(csv_file, newline='', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        cursor.execute("""
            INSERT INTO route_stops (route_id, stop_id, stop_sequence)
            VALUES (%s, %s, %s)
        """, (
            row['route_id'],
            row['stop_id'],
            row['stop_sequence']
        ))
conn.commit()

# --- 9. Load utility_accounts.csv ---
csv_file = os.path.join("data", "utility_accounts.csv")
with open(csv_file, newline='', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        cursor.execute("""
            INSERT INTO utility_accounts (address_id, account_number, service_type)
            VALUES (%s, %s, %s)
        """, (
            row['address_id'],
            row['account_number'],
            row['service_type']
        ))
conn.commit()

# --- 10. Load utility_readings.csv ---
csv_file = os.path.join("data", "utility_readings.csv")
with open(csv_file, newline='', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        cursor.execute("""
            INSERT INTO utility_readings (account_id, reading_date, `usage`, cost)
            VALUES (%s, %s, %s, %s)
        """, (
            row['account_id'],
            row['reading_date'],
            row['usage'],
            row['cost']
        ))
conn.commit()

# --- 11. Close connection ---
cursor.close()
conn.close()

print("🎉 All CSVs loaded successfully!")
