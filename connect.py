from sqlalchemy import create_engine
import pandas as pd
import matplotlib.pyplot as plt

engine = create_engine(
    "postgresql+psycopg2://darasemenova:password@localhost:5432/demo"
)

query = ("""
SELECT
    f.flight_id,
    r.departure_airport,
    r.arrival_airport,
    COUNT(bp.ticket_no) AS passengers,
    s.total_seats,
    ROUND(
        COUNT(bp.ticket_no) * 100.0 / s.total_seats,
        2
    ) AS load_percent
FROM flights f
JOIN routes r
    ON f.route_no = r.route_no
JOIN (
    SELECT 
        airplane_code,
        COUNT(seat_no) AS total_seats
    FROM seats
    GROUP BY airplane_code
) s
    ON r.airplane_code = s.airplane_code
LEFT JOIN boarding_passes bp
    ON f.flight_id = bp.flight_id
WHERE bp.ticket_no IS NOT NULL
GROUP BY
    f.flight_id,
    r.departure_airport,
    r.arrival_airport,
    s.total_seats
ORDER BY load_percent ASC;""")

df = pd.read_sql(query,engine)

problem_flights = df[df["load_percent"] < 50]

print(problem_flights)

problem_flights.to_csv("problem_flights.csv", index=False)


plt.hist(df["load_percent"], bins=20)
plt.title("Распределение загрузки рейсов")
plt.xlabel("Load percent")
plt.ylabel("Количество рейсов")
plt.show()


