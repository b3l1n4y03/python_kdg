import mysql.connector

# Maak verbinding met de database
mydb = mysql.connector.connect(
    host="HOST",
    user="root",
    password="PASSWORD",
    database="iot_management"
)

mycursor = mydb.cursor()

# Vraag de gebruiker om het sensor_id
sensor_id = input("Voer het sensor_id in waarvan je de laatste 5 metingen wilt ophalen: ")

# Haal de laatste 5 metingen op voor de opgegeven sensor
sql = "SELECT * FROM sensor_readings WHERE sensor_id = %s ORDER BY reading_timestamp DESC LIMIT 5"
val = (sensor_id,)
mycursor.execute(sql, val)

# Toon de resultaten
result = mycursor.fetchall()

if result:
    print("Laatste 5 metingen voor sensor_id", sensor_id, ":")
    for row in result:
        print(row)
else:
    print("Geen metingen gevonden voor sensor_id", sensor_id)

# Sluit de databaseverbinding
mycursor.close()
mydb.close()
