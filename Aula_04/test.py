import sqlite3

conn = sqlite3.connect(
    r"C:\Users\paulo\Desktop\MBA\Agents, Multi-Agents & Interoperability - 2AIER\Aula_04\runtime\memory.sqlite3"
)

cursor = conn.cursor()


cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = cursor.fetchall()

for table in tables:
    table_name = table[0]

    print(f"\n{'=' * 60}")
    print(f"TABLE: {table_name}")
    print('=' * 60)

    cursor.execute(f'SELECT * FROM "{table_name}"')

    # Print column names
    columns = [description[0] for description in cursor.description]
    print("Columns:", columns)

    # Print all records
    rows = cursor.fetchall()

    for row in rows:
        print(row)

    print(f"\nTotal records: {len(rows)}")

# Close connection
conn.close()