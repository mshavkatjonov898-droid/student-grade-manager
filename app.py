from flask import Flask, render_template_string, request, redirect

app = Flask(__name__)

students = []

@app.route('/')
def index():
    return render_template_string('''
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
            <table border="1">
                <tr>
                    <th>ID</th>
                    <th>Name</th>
                    <th>Grade</th>
                    <th>Delete</th>
                </tr>
                {% for student in students %}
                <tr>
                    <td>{{ student.id }}</td>
                    <td>{{ student.name }}</td>
                    <td>{{ student.grade }}</td>
                    <td><a href="/delete/{{ student.id }}">Delete</a></td>
                </tr>
                {% endfor %}
            </table>
            <p>Registered Students: {{ len(students) }}</p>
            <p>Passed Students: {{ passed_students_count }}</p>
            <p>Failed Students: {{ failed_students_count }}</p>
        </body>
        </html>
    ''', passed_students_count=sum(1 for student in students if grades.get_status(student['grade']) == "Passed"), failed_students_count=sum(1 for student in students if grades.get_status(student['grade']) == "Failed"))

@app.route('/', methods=['POST'])
def add_student():
    name = request.form['name']
    grade = request.form['grade']
    
    try:
        grade = int(grade)
        if not name or grade < 0 or grade > 100:
            raise ValueError("Invalid input")
        students.append({'id': len(students) + 1, 'name': name, 'grade': grade})
    except ValueError as e:
        return render_template_string('''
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
                <p>{{ e }}</p>
            </body>
            </html>
        ''', e=str(e))

    return redirect('/')

@app.route('/delete/<int:id>')
def delete_student(id):
    global students
    students = [student for student in students if student['id'] != id]
    return redirect('/')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
