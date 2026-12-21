import mysql.connector
from mysql.connector import Error

config = {
    "host": "localhost",
    "user": "root",
    "password": "your_password",
    "database": "company_db",  # Create this database in MySQL first
}

try:
    conn = mysql.connector.connect(**config)
    cursor = conn.cursor()

    # CREATE table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS employees (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100) NOT NULL,
            department VARCHAR(50),
            salary INT
        )
    """)

    # INSERT single row
    cursor.execute(
        "INSERT INTO employees (name, department, salary) VALUES (%s, %s, %s)",
        ("Riya", "Engineering", 85000),
    )

    # INSERT multiple rows
    rows = [
        ("Aarav", "Design", 70000),
        ("Meera", "Engineering", 92000),
    ]
    cursor.executemany(
        "INSERT INTO employees (name, department, salary) VALUES (%s, %s, %s)",
        rows,
    )
    conn.commit()  # Required for InnoDB writes

    # SELECT rows
    cursor.execute("SELECT id, name, department, salary FROM employees")
    for emp in cursor.fetchall():
        print(emp)

    # UPDATE a row (always include a WHERE clause)
    cursor.execute(
        "UPDATE employees SET salary = %s WHERE name = %s",
        (95000, "Riya"),
    )
    conn.commit()

    # DELETE a row
    cursor.execute("DELETE FROM employees WHERE name = %s", ("Aarav",))
    conn.commit()

except Error as err:
    print(f"MySQL error: {err}")
    if "conn" in locals() and conn.is_connected():
        conn.rollback()

finally:
    if "cursor" in locals():
        cursor.close()
    if "conn" in locals() and conn.is_connected():
        conn.close()
