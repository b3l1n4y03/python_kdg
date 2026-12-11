import mysql.connector

# Maak verbinding met de database
mydb = mysql.connector.connect(
    host="HOST",
    user="root",
    password="PASSWORD",
    database="iot_management"
)

mycursor = mydb.cursor()

# Selecteer apparaten die onderhoud nodig hebben, inclusief log_date
sql = """
SELECT devices.id, devices.device_type, maintenance_logs.log_date
FROM devices
LEFT JOIN maintenance_logs ON devices.id = maintenance_logs.device_id
WHERE maintenance_logs.log_date IS NULL
   OR maintenance_logs.log_date < NOW() - INTERVAL 6 MONTH
"""
mycursor.execute(sql)

# Toon de resultaten
result = mycursor.fetchall()

if result:
    print("Apparaten die onderhoud nodig hebben:")
    for row in result:
        device_id, device_type, log_date = row
        print(f"Device ID: {device_id}, Type: {device_type}, Laatste log: {log_date}")
else:
    print("Geen apparaten gevonden die onderhoud nodig hebben.")

# Sluit de databaseverbinding
mycursor.close()
mydb.close()
