import sqlite3
from datetime import datetime
import pytz

def get_ph_time():
    ph_tz = pytz.timezone('Asia/Taipei')
    return datetime.now(ph_tz).strftime('%Y-%m-%d %I:%M %p')

def init_db():
    conn = sqlite3.connect('predictions.db')
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS predictions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            sepal_length REAL,
            sepal_width REAL,
            petal_length REAL,
            petal_width REAL,
            prediction TEXT,
            timestamp TEXT
        )
    ''')
    conn.commit()
    conn.close()

def save_prediction(sepal_length, sepal_width, petal_length, petal_width, prediction):
    conn = sqlite3.connect('predictions.db')
    c = conn.cursor()
    c.execute('''
        INSERT INTO predictions (sepal_length, sepal_width, petal_length, petal_width, prediction, timestamp)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (sepal_length, sepal_width, petal_length, petal_width, prediction, get_ph_time()))
    conn.commit()
    conn.close()

def get_all_predictions():
    conn = sqlite3.connect('predictions.db')
    c = conn.cursor()
    c.execute('SELECT * FROM predictions')
    rows = c.fetchall()
    conn.close()
    return rows