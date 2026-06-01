import sqlite3
import json

conn = sqlite3.connect("storage/orchestrator.db")
cursor = conn.cursor()

cursor.execute("SELECT id, tool, action, target, success, timestamp FROM results")
rows = cursor.fetchall()

print("\n--- DATABASE CONTENTS ---")
for row in rows:
    print(row)

conn.close()
