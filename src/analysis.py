import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

def analyze_data():
    conn = sqlite3.connect("transport.db")

    df = pd.read_sql_query("SELECT * FROM passenger_trips", conn)

    print("\n--- Total Passengers ---")
    print(df["passenger_count"].sum())

    print("\n--- Total Revenue ---")
    print(df["ticket_revenue"].sum())

    print("\n--- Route-wise Passenger Analysis ---")
    route_data = df.groupby("route_name")["passenger_count"].sum()
    print(route_data)

    print("\n--- Monthly Passenger Analysis ---")
    df["trip_date"] = pd.to_datetime(df["trip_date"])
    df["month"] = df["trip_date"].dt.strftime("%B")

    monthly_data = df.groupby("month")["passenger_count"].sum()
    print(monthly_data)

    conn.close()

    route_data.plot(kind="bar", title="Passengers by Route")
    plt.xlabel("Bus Route")
    plt.ylabel("Total Passengers")
    plt.tight_layout()
    plt.savefig("outputs/route_passengers.png")
    plt.show()

    monthly_data.plot(kind="bar", title="Monthly Passenger Trend")
    plt.xlabel("Month")
    plt.ylabel("Total Passengers")
    plt.tight_layout()
    plt.savefig("outputs/monthly_passengers.png")
    plt.show()