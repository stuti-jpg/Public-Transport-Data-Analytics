# Public Transport Data Analytics System

## Project Overview
The Public Transport Data Analytics System is a Python-based data analysis project that analyzes passenger travel records to identify passenger trends, route performance, and ticket revenue.

It uses sample transport data to generate useful insights through data analysis and visual charts.

## Technologies Used
- Python
- Pandas
- SQLite
- SQL
- Matplotlib

## Key Features
- Import passenger travel data from CSV files.
- Store passenger records in an SQLite database.
- Calculate total passenger count.
- Calculate total ticket revenue.
- Analyze passenger counts by bus route.
- Analyze monthly passenger trends.
- Generate bar charts for visual reporting.

## Project Structure
```text
Public-Transport-Data-Analytics/
├── data/
│   └── passenger_trips.csv
├── outputs/
│   ├── route_passengers.png
│   └── monthly_passengers.png
├── src/
│   ├── database.py
│   ├── analysis.py
│   └── main.py
├── requirements.txt
└── README.md
```

## How to Run
1. Install the required libraries:
   `py -m pip install -r requirements.txt`
2. Run the project:
   `py src/main.py`

## Sample Data
This project uses simulated passenger trip records for demonstration and learning purposes. The dataset does not represent official live public transport records.

## Output
The system generates:
- Route-wise passenger analysis chart.
- Monthly passenger trend chart.

## Author
GitHub: https://github.com/stuti-jpg

## Project Charts

### Passengers by Route
![Route Passenger Chart](outputs/route_passengers.png)

### Monthly Passenger Trend
![Monthly Passenger Chart](outputs/monthly_passengers.png)