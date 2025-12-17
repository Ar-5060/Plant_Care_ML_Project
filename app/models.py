# app/models.py

import mysql.connector
from config import DB_CONFIG


def get_db_connection():
    conn = mysql.connector.connect(
        host=DB_CONFIG["host"],
        user=DB_CONFIG["user"],
        password=DB_CONFIG["password"],
        database=DB_CONFIG["database"]
    )
    return conn


# ---------- Plant functions ----------

def get_all_plants():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM plants ORDER BY id DESC")
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return rows


def add_plant(plant_name, watering_frequency, last_watered, notes_encrypted=None):
    conn = get_db_connection()
    cursor = conn.cursor()
    query = """
        INSERT INTO plants (plant_name, watering_frequency, last_watered, notes)
        VALUES (%s, %s, %s, %s)
    """
    cursor.execute(query, (plant_name, watering_frequency, last_watered, notes_encrypted))
    conn.commit()
    cursor.close()
    conn.close()



# ---------- User functions (login/register) ----------

def create_user(username, password_cipher):
    conn = get_db_connection()
    cursor = conn.cursor()
    query = "INSERT INTO users (username, password_cipher) VALUES (%s, %s)"
    cursor.execute(query, (username, password_cipher))
    conn.commit()
    cursor.close()
    conn.close()


def get_user_by_username(username):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    query = "SELECT * FROM users WHERE username = %s"
    cursor.execute(query, (username,))
    user = cursor.fetchone()
    cursor.close()
    conn.close()
    return user
