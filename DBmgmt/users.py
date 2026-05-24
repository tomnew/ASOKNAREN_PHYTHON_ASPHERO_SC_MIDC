import psycopg2

# 1. Connect to the database
conn_params = {
    "dbname": "ATPDB",
    "user": "postgres",
    "password": "aspiranttribe2020$",
    "host": "localhost",
    "port": "5432"
}

try:
    # The connection context manager will automatically COMMIT changes if successful,
    # or ROLLBACK if an error occurs.
    with psycopg2.connect(**conn_params) as conn:
        
        # The cursor context manager automatically CLOSES the cursor when done
        with conn.cursor() as cur:
            
            # --- Example 1: Creating a table --- ONLY if the table is not in the database already
            cur.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id SERIAL PRIMARY KEY,
                    name VARCHAR(100),
                    email VARCHAR(100) UNIQUE
                );
            """)
            
            # --- Example 2: Inserting data Safely ---
            # NEVER use string formatting like f"INSERT ... '{name}'" (SQL Injection risk!)
            # Always use %s placeholders and pass data as a tuple/list.
            user_data = ("Laya", "laya@example.com")
            cur.execute("INSERT INTO users (name, email) VALUES (%s, %s);", user_data)
            
            # --- Example 3: Fetching data ---
            cur.execute("SELECT id, name, email FROM users;")
            
            # Fetch options: fetchone(), fetchall(), or fetchmany(size)
            rows = cur.fetchall()
            for row in rows:
                print(f"ID: {row[0]}, Name: {row[1]}, Email: {row[2]}")

    print("Database operations completed successfully!")

except Exception as error:
    print(f"Error connecting to database: {error}")