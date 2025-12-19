from database import Database
from inspector import DatabaseInspector
from table_manager import TableManager
from join_queries import JoinQueries
from menu import Menu

DB_PATH = "my_bigdata_infra2.db"


class App:
    def __init__(self):
        self.db = Database(DB_PATH)
        self.inspector = DatabaseInspector(self.db)
        self.tm = TableManager(self.db, self.inspector)
        self.jq = JoinQueries(self.db)

    def run(self):
        while True:
            Menu.main()
            choice = input("Выбор: ")

            if choice == "1":
                tables = self.inspector.get_tables()
                for t in tables:
                    print(t)

            elif choice == "2":
                tables = self.inspector.get_tables()
                for i, t in enumerate(tables, 1):
                    print(f"{i}. {t}")

                idx = int(input("Выберите таблицу: ")) - 1
                self.tm.set_table(tables[idx])
                self.table_menu()

            elif choice == "3":
                self.join_menu()

            elif choice == "0":
                self.db.close()
                break

    def table_menu(self):
        while True:
            Menu.table()
            choice = input("Команда: ")

            if choice == "1":
                self.tm.show_all()

            elif choice == "2":
                self.tm.insert()

            elif choice == "3":
                self.tm.update()

            elif choice == "4":
                self.tm.delete()

            elif choice == "0":
                break

    def join_menu(self):
        while True:
            Menu.joins()
            choice = input("JOIN: ")

            if choice == "1":
                for row in self.jq.jobs_with_framework_and_storage():
                    print(dict(row))

            elif choice == "2":
                for row in self.jq.storage_used_in_jobs():
                    print(dict(row))

            elif choice == "0":
                break


if __name__ == "__main__":
    App().run()
