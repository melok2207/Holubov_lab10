import mysql.connector
from tabulate import tabulate

conn = mysql.connector.connect(
    host="localhost",
    user="admin",
    password="12345",
    database="cinema",
    port=3306
)

cur = conn.cursor()

print("Підключення успішне")

tables = ["films", "cinemas", "screenings"]

for table in tables:
    cur.execute(f"SELECT * FROM {table}")

    rows = cur.fetchall()

    print(f"\nTABLE: {table}")

    print(
        tabulate(
            rows,
            headers=[i[0] for i in cur.description],
            tablefmt="grid"
        )
    )

print("\n--- Комедії ---")

cur.execute("""
SELECT * FROM films
WHERE genre='комедія'
""")

print(tabulate(
    cur.fetchall(),
    headers=[i[0] for i in cur.description],
    tablefmt="grid"
))

print("\n--- Фільми за рейтингом ---")

cur.execute("""
SELECT title, rating
FROM films
ORDER BY rating DESC
""")

print(tabulate(
    cur.fetchall(),
    headers=[i[0] for i in cur.description],
    tablefmt="grid"
))

print("\n--- Кількість фільмів кожного жанру ---")

cur.execute("""
SELECT genre, COUNT(*) as count_films
FROM films
GROUP BY genre
""")

print(tabulate(
    cur.fetchall(),
    headers=[i[0] for i in cur.description],
    tablefmt="grid"
))

cur.close()
conn.close()