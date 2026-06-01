import sqlite3
import json
from datetime import datetime

class Database:
    def __init__(self, db_path="storage/orchestrator.db"):
        self.db_path = db_path
        self._create_tables()

    def _create_tables(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS results (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                tool TEXT,
                action TEXT,
                target TEXT,
                success BOOLEAN,
                result TEXT,
                timestamp TEXT
            )
        """)

        conn.commit()
        conn.close()

    def insert_result(self, tool, action, target, success, result):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO results (tool, action, target, success, result, timestamp)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            tool,
            action,
            target,
            success,
            json.dumps(result),
            datetime.now().isoformat()
        ))

        conn.commit()
        conn.close()
