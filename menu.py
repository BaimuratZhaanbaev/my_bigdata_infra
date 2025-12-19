class Menu:
    @staticmethod
    def main():
        print("""
1. Показать таблицы
2. Выбрать таблицу
3. JOIN-запросы
0. Выход
""")

    @staticmethod
    def table():
        print("""
1. Показать записи
2. Добавить запись
3. Обновить запись
4. Удалить запись
0. Назад
""")

    @staticmethod
    def joins():
        print("""
1. ProcessingFramework ↔ ProcessingJobs ↔ StorageSystem
2. StorageSystem ↔ ProcessingJobs
0. Назад
""")
