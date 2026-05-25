from flask import Flask, render_template, request, redirect
import sqlite3
from datetime import date

app = Flask(__name__)

# Create Database
conn = sqlite3.connect('database.db')
cur = conn.cursor()

cur.execute('''
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    roll TEXT,
    course TEXT
)
''')

cur.execute('''
CREATE TABLE IF NOT EXISTS attendance (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_name TEXT,
    date TEXT,
    status TEXT
)
''')

conn.commit()
conn.close()


@app.route('/')
def home():
    conn = sqlite3.connect('database.db')
    cur = conn.cursor()

    cur.execute("SELECT * FROM students")
    students = cur.fetchall()

    conn.close()

    return render_template('index.html', students=students)


@app.route('/add', methods=['GET', 'POST'])
def add_student():

    if request.method == 'POST':

        name = request.form['name']
        roll = request.form['roll']
        course = request.form['course']

        conn = sqlite3.connect('database.db')
        cur = conn.cursor()

        cur.execute(
            "INSERT INTO students (name, roll, course) VALUES (?, ?, ?)",
            (name, roll, course)
        )

        conn.commit()
        conn.close()

        return redirect('/')

    return render_template('add_student.html')


@app.route('/attendance', methods=['GET', 'POST'])
def mark_attendance():

    conn = sqlite3.connect('database.db')
    cur = conn.cursor()

    cur.execute("SELECT * FROM students")
    students = cur.fetchall()

    if request.method == 'POST':

        today = str(date.today())

        for student in students:

            status = request.form.get(str(student[0]))

            cur.execute(
                "INSERT INTO attendance (student_name, date, status) VALUES (?, ?, ?)",
                (student[1], today, status)
            )

        conn.commit()
        conn.close()

        return redirect('/records')

    conn.close()

    return render_template('attendance.html', students=students)


@app.route('/records')
def records():

    conn = sqlite3.connect('database.db')
    cur = conn.cursor()

    cur.execute("SELECT * FROM attendance")
    records = cur.fetchall()

    conn.close()

    return render_template('records.html', records=records)


@app.route('/delete/<int:id>')
def delete_student(id):

    conn = sqlite3.connect('database.db')
    cur = conn.cursor()

    cur.execute("DELETE FROM students WHERE id=?", (id,))

    conn.commit()
    conn.close()

    return redirect('/')


if __name__ == '__main__':
    app.run(debug=True)