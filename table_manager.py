class TableManager:
    def __init__(self, db, inspector):
        self.db = db
        self.inspector = inspector
        self.table = None
        self.pk = None

    def set_table(self, table_name):
        self.table = table_name
        self.pk = self.inspector.get_primary_key(table_name)

    def show_all(self, limit=10):
        rows = self.db.execute(
            f"SELECT * FROM {self.table} LIMIT ?", (limit,)
        )
        for row in rows:
            print(dict(row))

    def insert(self):
        columns = self.inspector.get_columns(self.table)
        data = {}

        print("Введите значения полей:")
        for col, _ in columns:
            if col == self.pk:
                continue
            data[col] = input(f"{col}: ")

        cols = ", ".join(data.keys())
        placeholders = ", ".join("?" for _ in data)
        self.db.execute(
            f"INSERT INTO {self.table} ({cols}) VALUES ({placeholders})",
            tuple(data.values())
        )
        print("Запись добавлена.")

    def update(self):
        record_id = input(f"Введите {self.pk}: ")
        columns = self.inspector.get_columns(self.table)
        data = {}

        for col, _ in columns:
            if col == self.pk:
                continue
            value = input(f"{col} (оставьте пустым, если не менять): ")
            if value:
                data[col] = value

        if not data:
            print("Нет данных для обновления.")
            return

        assignments = ", ".join(f"{k}=?" for k in data)
        self.db.execute(
            f"UPDATE {self.table} SET {assignments} WHERE {self.pk}=?",
            (*data.values(), record_id)
        )
        print("Запись обновлена.")

    def delete(self):
        record_id = input(f"Введите {self.pk}: ")
        self.db.execute(
            f"DELETE FROM {self.table} WHERE {self.pk}=?",
            (record_id,)
        )
        print("Запись удалена.")
