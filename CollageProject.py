import mysql.connector
from mysql.connector import Error

def connect_to_db():
    try:
        # MySQL database se connection establish karen
        conn = mysql.connector.connect(
            host="localhost",        # MySQL server ka host (yaha pe local machine)
            user="root",             # MySQL ka username (default 'root' hota hai)
            password="", # MySQL ka password
            database="year2"  # Jis database se connect karna hai, uska naam
        )
        if conn.is_connected():
            print("MySQL Database se successfully connect ho gaye!")
        else:
            print("Not Connected");
            return conn  # Connection object return karein
    except Error as e:
        print(f"Error: {e}")
        return None  # Agar error ho toh None return karein

# Connection test karne ke liye function call
db_connection = connect_to_db()

# Agar connection successful ho toh aap queries execute kar sakte hain
if db_connection:
    db_connection.close()  # Connection ko close karen jab kaam ho jaye
