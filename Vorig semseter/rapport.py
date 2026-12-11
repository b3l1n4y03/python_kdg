import mysql.connector

# Maak verbinding met de database
mydb = mysql.connector.connect(
    host="HOST",
    user="root",
    password="PASSWORD",
    database="iot_management"
)

mycursor = mydb.cursor()

# Genereer een rapport dat voor elke klant de naam van hun apparaten toont
sql = """
SELECT customers.id, customers.first_name, 
       COUNT(DISTINCT devices.id) AS device_count, 
       COUNT(DISTINCT sensors.id) AS sensor_count,
       GROUP_CONCAT(DISTINCT devices.device_type) AS device_names
FROM customers
LEFT JOIN devices ON customers.id = devices.customer_id
LEFT JOIN sensors ON devices.id = sensors.device_id
GROUP BY customers.id
"""
mycursor.execute(sql)

# Toon de resultaten
result = mycursor.fetchall()

if result:
    print("Rapport van klanten en hun apparaten en sensoren:")
    for row in result:
        customer_name, device_count, sensor_count, device_names = row[1], row[2], row[3], row[4]
        print(f"Customer: {customer_name}, Devices: {device_count}, Sensors: {sensor_count}, Device Names: {device_names}")
else:
    print("Geen klanten gevonden.")

# Sluit de databaseverbinding
mycursor.close()
mydb.close()
