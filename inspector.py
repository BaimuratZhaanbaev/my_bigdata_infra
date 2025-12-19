class DatabaseInspector:
    def __init__(self, db):
        self.db = db

    def get_tables(self):
        rows = self.db.execute("""
            SELECT name FROM sqlite_master
            WHERE type='table' AND name NOT LIKE 'sqlite_%'
        """)
        return [row["name"] for row in rows]

    def get_columns(self, table_name):
        rows = self.db.execute(f"PRAGMA table_info({table_name})")
        return [(row["name"], row["type"]) for row in rows]

    def get_primary_key(self, table_name):
        rows = self.db.execute(f"PRAGMA table_info({table_name})")
        for row in rows:
            if row["pk"] == 1:
                return row["name"]
        return None
