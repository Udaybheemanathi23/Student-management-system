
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


# Add student
@app.route('/add_student', methods=['POST'])
def add_student():
    name = request.form.get('name', '').strip()
    email = request.form.get('email', '').strip()
    course = request.form.get('course', '').strip()

    if name and email and course:
        highest_id = max(
            [int(s['id'][3:]) for s in students],
            default=0
        )
        new_id = f"STU{highest_id + 1:03d}"

        students.append({
            "id": new_id,
            "name": name,
            "email": email,
            "course": course
        })

    return redirect(url_for('home'))


# Edit student
@app.route('/edit_student/<student_id>', methods=['GET', 'POST'])
def edit_student(student_id):

    student = next(
        (s for s in students if s['id'] == student_id),
        None
    )

    if student is None:
        return "Student not found", 404

    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip()
        course = request.form.get('course', '').strip()

        if name and email and course:
            student['name'] = name
            student['email'] = email
            student['course'] = course

            return redirect(url_for('home'))

    return render_template('edit_student.html', student=student)


# Delete student
@app.route('/delete_student/<student_id>', methods=['POST'])
def delete_student(student_id):

    global students

    students = [
        s for s in students if s['id'] != student_id
    ]

    return redirect(url_for('home'))


if __name__ == '__main__':
    app.run(debug=True)
