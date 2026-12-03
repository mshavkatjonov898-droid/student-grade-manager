from flask import Flask, render_template_string, request, redirect

import grades

app = Flask(__name__)

students = []
next_id = 1

PAGE = '''
<!DOCTYPE html>
<html>
<head>
    <title>Student Records</title>
</head>
<body>
    <h1>Student Records</h1>
    <form method="post">
        <label for="name">Name:</label>
        <input type="text" id="name" name="name"><br><br>
        <label for="grade">Grade:</label>
        <input type="number" id="grade" name="grade"><br><br>
        <input type="submit" value="Add Student">
    </form>
    {% if error %}<p style="color: red;">{{ error }}</p>{% endif %}
    <table border="1">
        <tr>
            <th>ID</th>
            <th>Name</th>
            <th>Grade</th>
            <th>Delete</th>
        </tr>
        {% for student in students %}
        <tr>
            <td>{{ student['id'] }}</td>
            <td>{{ student['name'] }}</td>
            <td>{{ student['grade'] }}</td>
            <td><a href="/delete/{{ student['id'] }}">Delete</a></td>
        </tr>
        {% endfor %}
    </table>
    <p>Registered Students: {{ students|length }}</p>
    <p>Passed Students: {{ passed_students_count }}</p>
    <p>Failed Students: {{ failed_students_count }}</p>
</body>
</html>
'''


def render_page(error=None):
    passed = sum(1 for s in students if grades.get_status(s['grade']) == "Passed")
    failed = sum(1 for s in students if grades.get_status(s['grade']) == "Failed")
    return render_template_string(
        PAGE,
        students=students,
        passed_students_count=passed,
        failed_students_count=failed,
        error=error,
    )


@app.route('/')
def index():
    return render_page()


@app.route('/', methods=['POST'])
def add_student():
    global next_id
    name = request.form.get('name', '').strip()
    grade = request.form.get('grade', '')

    try:
        grade = int(grade)
        if not name or grade < 0 or grade > 100:
            raise ValueError("Invalid input: enter a name and a grade from 0 to 100.")
    except ValueError as e:
        return render_page(error=str(e)), 400

    students.append({'id': next_id, 'name': name, 'grade': grade})
    next_id += 1
    return redirect('/')


@app.route('/delete/<int:id>')
def delete_student(id):
    global students
    students = [student for student in students if student['id'] != id]
    return redirect('/')


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
