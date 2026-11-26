import psycopg2
import os
from dotenv import load_dotenv

# Load environment
load_dotenv()

# Connect to database
conn = psycopg2.connect(
    os.getenv("DATABASE_URL", "postgresql://postgres:CHANGE_ME@localhost:5432/pythonapi")
)

cur = conn.cursor()
cur.execute("""
    SELECT table_name 
    FROM information_schema.tables 
    WHERE table_schema = 'public'
    ORDER BY table_name
""")

tables = cur.fetchall()
print('Tables in database:')
for table in tables:
    print(f'  - {table[0]}')

cur.close()
conn.close()
