import sqlite3
import pandas as pd

def create_database():
    conn = sqlite3.connect("transport.db")

    df = pd.read_csv("data/passenger_trips.csv")

    df.to_sql("passenger_trips", conn, if_exists="replace", index=False)

    conn.close()

    print("Database created successfully!")
    print("Passenger data imported into SQLite.")