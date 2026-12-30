import sqlite3
from flask import Flask, render_template_string, request, redirect

app = Flask(__name__)

PAGE = """
<h1>Student Record Manager</h1>
<form method="post" action="/add">
  Name: <input name="name" required>
  Marks: <input name="marks" type="number" required>
  <button>Add</button>
</form>
<br>
<table border="1">
  <tr><th>ID</th><th>Name</th><th>Marks</th></tr>
  {% for s in students %}
  <tr><td>{{ s[0] }}</td><td>{{ s[1] }}</td><td>{{ s[2] }}</td>
    <td><form method="post" action="/delete/{{ s[0] }}">
      <button>Delete</button></form></td></tr>
  {% endfor %} 
</table>
<p>Average marks: {{ average }}</p>
<p>Highest marks: {{ highest }}</p>
"""

@app.route("/")
def home():
    db = sqlite3.connect("students.db")
    students = db.execute("SELECT * FROM students").fetchall()
    average, highest = db.execute(
        "SELECT ROUND(AVG(marks), 2), MAX(marks) FROM students").fetchone()
    db.close()
    return render_template_string(PAGE, students=students,
                                  average=average, highest=highest)

@app.route("/add", methods=["POST"])
def add():
    name = request.form["name"]
    marks = int(request.form["marks"])
    db = sqlite3.connect("students.db")
    db.execute("INSERT INTO students(name, marks) VALUES (?, ?)",
               (name, marks))
    db.commit()
    db.close()
    return redirect("/")

@app.route("/delete/<int:sid>", methods=["POST"])
def delete(sid):
    db = sqlite3.connect("students.db")
    db.execute("DELETE FROM students WHERE id = ?", (sid,))
    db.commit()
    db.close()
    return redirect("/")

app.run(debug=True)