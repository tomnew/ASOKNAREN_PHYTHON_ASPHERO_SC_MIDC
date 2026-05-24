import psycopg2

# 1. Connect to the database
conn_params = {
    "dbname": "ATPDB",
    "user": "postgres",
    "password": "aspiranttribe2020$",
    "host": "localhost",
    "port": "5432",
    "options": "-c search_path=library_mgmt,public"
}

try:
    # The connection context manager will automatically COMMIT changes if successful,
    # or ROLLBACK if an error occurs.
    with psycopg2.connect(**conn_params) as conn:
        
        # The cursor context manager automatically CLOSES the cursor when done
        with conn.cursor() as cur:
            
            # --- Example 1: Creating a table --- ONLY if the table is not in the database already
            cur.execute("""
                CREATE TABLE IF NOT EXISTS animals (
                    animalid SERIAL PRIMARY KEY,
                    animalname VARCHAR(100) UNIQUE,
                    speciestype VARCHAR(100),
                    age INTEGER  
                );
            """)
            
            # --- Example 2: Inserting data Safely ---
            # NEVER use string formatting like f"INSERT ... '{name}'" (SQL Injection risk!)
            # Always use %s placeholders and pass data as a tuple/list.
            animal_data = ("Tiger", "Mammal", 2)
            cur.execute("INSERT INTO animals (animalname, speciestype, age) VALUES (%s, %s, %s);", animal_data)
            
            # --- Example 3: Fetching data ---
            cur.execute("SELECT animalid, animalname, speciestype, age FROM animals;")
            
            # Fetch options: fetchone(), fetchall(), or fetchmany(size)
            rows = cur.fetchall()
            for row in rows:
                print(f"ID: {row[0]}, Name: {row[1]}, Species: {row[2]}, Age: {row[3]}")

    print("Database operations completed successfully!")

except Exception as error:
    print(f"Error connecting to database: {error}")