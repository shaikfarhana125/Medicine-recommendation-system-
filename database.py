import sqlite3

# Connect to (or create) the database
conn = sqlite3.connect('users.db')
c = conn.cursor()

# Create users table
c.execute('''
    CREATE TABLE IF NOT EXISTS users (
        username TEXT PRIMARY KEY,
        email TEXT NOT NULL,
        password TEXT NOT NULL
    )
''')

# Save changes and close connection
conn.commit()
conn.close()

print("✅ users.db database and users table created successfully.")
