import mysql.connector
import psycopg2

mysql_conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="M HASSAN4567",
    database="umar"
)

mysql_cursor = mysql_conn.cursor()
mysql_cursor.execute("SELECT full_name FROM madni")
rows = mysql_cursor.fetchall()

pg_conn = psycopg2.connect(
    host="localhost",
    user="postgres",
    password="M Hassan.2233",
    database="Husnain"
)

pg_cursor = pg_conn.cursor()

for row in rows:
    full_name = row[0]             
    parts = full_name.split(" ")   

    first = parts[0]             
    last = " ".join(parts[1:])     

    # pg_cursor.execute(
    #     "INSERT INTO Ali_pg (first_name, last_name) VALUES (%s, %s)",
    #     (first, last)
    # )
    pg_cursor.execute(
        f"INSERT INTO Ali_pg {first}, {last}) VALUES (%s, %s)"
    )
pg_conn.commit()

print("Done ✔")
