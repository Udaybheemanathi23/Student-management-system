from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Temporary student data
students = [
    {
        "id": "STU001",
        "name": "Rahul",
        "email": "rahul@gmail.com",
        "course": "Computer Science"
    },
    {
        "id": "STU002",
        "name": "Priya",
        "email": "priya@gmail.com",
        "course": "Information Technology"
    },
    {
        "id": "STU003",
        "name": "Arjun",
        "email": "arjun@gmail.com",
        "course": "Electronics"
    }
]


@app.route('/')
def home():
    return render_template('index.html', students=students)


@app.route('/add_student', methods=['POST'])
def add_student():
    name = request.form.get('name', '').strip()
    email = request.form.get('email', '').strip()
    course = request.form.get('course', '').strip()

    if name and email and course:
        new_id = f"STU{len(students) + 1:03d}"

        students.append({
            "id": new_id,
            "name": name,
            "email": email,
            "course": course
        })

    return redirect(url_for('home'))


if __name__ == '__main__':
    app.run(debug=True)