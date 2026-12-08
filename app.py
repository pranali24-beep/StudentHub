
from flask import Flask, render_template, request, redirect

from database import (
    create_database,
    add_task,
    get_tasks,
    complete_task,
    get_task_counts,
    delete_task,
    add_assignment,
    get_assignments,
    delete_assignment,
    add_timetable,
    get_timetable,
    delete_timetable
)
app = Flask(__name__)

create_database()

@app.route('/')
def home():
    tasks = get_tasks()
    assignments = get_assignments()
    timetable = get_timetable()
    total_tasks, completed_tasks = get_task_counts()

    return render_template(
        'index.html',
        tasks=tasks,
        assignments=assignments,
        timetable=timetable,
        total_tasks=total_tasks,
        completed_tasks=completed_tasks
    )


@app.route('/add_task', methods=['POST'])
def add_task_route():
    title = request.form.get('title')

    if title:
        add_task(title)

    return redirect('/')


@app.route('/complete_task/<int:task_id>')
def complete_task_route(task_id):
    complete_task(task_id)
    return redirect('/')


@app.route('/delete_task/<int:task_id>')
def delete_task_route(task_id):
    delete_task(task_id)
    return redirect('/')

@app.route('/delete_assignment/<int:assignment_id>')
def delete_assignment_route(assignment_id):
    delete_assignment(assignment_id)
    return redirect('/')

@app.route('/add_timetable', methods=['POST'])
def add_timetable_route():
    subject = request.form.get('subject')
    day = request.form.get('day')
    start_time = request.form.get('start_time')
    end_time = request.form.get('end_time')

    if subject and day and start_time and end_time:
        add_timetable(subject, day, start_time, end_time)

    return redirect('/')

@app.route('/delete_timetable/<int:timetable_id>')
def delete_timetable_route(timetable_id):
    delete_timetable(timetable_id)
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)

@app.route('/add_assignment', methods=['POST'])
def add_assignment_route():
    title = request.form.get('title')
    due_date = request.form.get('due_date')

    if title and due_date:
        add_assignment(title, due_date)

    return redirect('/')

