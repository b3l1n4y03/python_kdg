import mysql.connector

# Maak verbinding met de database
mydb = mysql.connector.connect(
    host="HOST",
    user="root",
    password="PASSWORD",
    database="iot_management"
)

mycursor = mydb.cursor()

# Vraag om sensor_id en reading_value via user input
sensor_id = input("Voer het sensor_id in: ")
reading_value = input("Voer de waarde van de meting (reading_value) in: ")

# Voeg de nieuwe sensormeting toe aan de sensor_readings tabel
sql = "INSERT INTO sensor_readings (sensor_id, reading_value, reading_timestamp) VALUES (%s, %s, NOW())"
val = (sensor_id, reading_value)
mycursor.execute(sql, val)

# Commit de transactie
mydb.commit()

print("Nieuwe sensormeting toegevoegd.")

# Sluit de databaseverbinding
mycursor.close()
mydb.close()
