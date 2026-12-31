from database import create_database
from analysis import analyze_data

print("PUBLIC TRANSPORT DATA ANALYTICS SYSTEM")
print("-------------------------------------")

create_database()

print("\nStarting data analysis...")

analyze_data()

print("\nAnalysis completed successfully!")