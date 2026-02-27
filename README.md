# flight_load
SQL + Python project for analyzing airline flight load factor and identifying low-performing flights.
Project Description:
This project analyzes airline flight load factors using data from a PostgreSQL database.
The goal of the analysis is to identify flights with low passenger load and evaluate the overall distribution of flight efficiency.

Business Objective:
To identify underperforming flights with a load factor below 50%, which may potentially be unprofitable.
The load factor metric is calculated using the following formula:
Load Percent = (Number of Passengers / Total Number of Seats) × 100

Data Sources:
The project uses the following database tables:
flights — flight information
routes — route details and aircraft type
seats — aircraft seat data
boarding_passes — passenger boarding data

Analysis Logic: 
Joining tables using SQL JOIN operations
Counting the number of passengers per flight
Calculating the total number of seats per aircraft
Computing the load factor (load_percent)
Sorting flights by load level
Filtering flights with load below 50%
Exporting underperforming flights to a CSV file
Creating a histogram to visualize load distribution

Technologies Used:
PostgreSQL (SQL queries)
Python
Pandas
SQLAlchemy
Matplotlib

Results:
As a result of the analysis:
Flights with load factors below 50% were identified
A file named problem_flights.csv was generated containing underperforming flights
A histogram of flight load distribution was created

This project demonstrates skills in SQL querying, database integration with Python, data processing using pandas, and basic data visualization
