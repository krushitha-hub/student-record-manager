import sqlite3

def get_number(message):
    while True:
        try:
            return int(input(message))
        except ValueError:
            print("Please enter a number")

class StudentManager:
    def __init__(self):
        self.db = sqlite3.connect("students.db")
        self.db.execute("""CREATE TABLE IF NOT EXISTS students(
            id INTEGER PRIMARY KEY, name TEXT, marks INTEGER)""")

    def add(self):
        name = input("Name: ")
        marks = get_number("Marks: ")
        self.db.execute("INSERT INTO students(name, marks) VALUES (?, ?)",
                        (name, marks))
        self.db.commit()

    def view(self):
        for row in self.db.execute("SELECT * FROM students"):
            print(row)

    def search(self):
        name = input("Name to search: ")
        for row in self.db.execute(
                "SELECT * FROM students WHERE name = ?", (name,)):
            print(row)

    def delete(self):
        sid = get_number("ID to delete: ")
        self.db.execute("DELETE FROM students WHERE id = ?", (sid,))
        self.db.commit()

    def update(self):
        sid = get_number("ID to edit: ")
        marks = get_number("New marks: ")
        self.db.execute("UPDATE students SET marks = ? WHERE id = ?",
                        (marks, sid))
        self.db.commit()

app = StudentManager()

while True:
    choice = input("1 Add, 2 View, 3 Exit, 4 Search, 5 Delete, 6 Update: ")
    if choice == "1":
        app.add()
    elif choice == "2":
        app.view()
    elif choice == "3":
        break
    elif choice == "4":
        app.search()
    elif choice == "5":
        app.delete()
    elif choice == "6":
        app.update()

app.db.close()