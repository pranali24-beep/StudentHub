from asyncio import events
from datetime import date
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
    delete_timetable,
    add_exam,
    get_exams,
    delete_exam,
    add_note,
    get_notes,
    delete_note,
    add_event,
    get_events,
    delete_event
)
app = Flask(__name__, static_folder='Static')

create_database()

@app.route('/tasks')
def tasks_page():
    tasks = get_tasks()
    return render_template('tasks.html', tasks=tasks)

@app.route('/timetable')
def timetable_page():
    timetable = get_timetable()
    return render_template('timetable.html', timetable=timetable)

@app.route('/assignments')
def assignments_page():
    assignments = get_assignments()
    return render_template('assignments.html', assignments=assignments)

@app.route('/exams')
def exams_page():
    exams = get_exams()
    today = date.today()

    exam_list = []

    for exam in exams:
        exam_date = date.fromisoformat(exam[2])
        days_left = (exam_date - today).days

        exam_list.append({
            "id": exam[0],
            "subject": exam[1],
            "exam_date": exam[2],
            "days_left": days_left
        })

    return render_template('exams.html', exams=exam_list)

@app.route('/notes')
def notes_page():
    notes = get_notes()
    return render_template('notes.html', notes=notes)
@app.route('/calendar')
def calendar_page():
    events = get_events()
    return render_template('calender.html', events=events)

@app.route('/')
def home():
    tasks = get_tasks()
    assignments = get_assignments()
    timetable = get_timetable()
    exams = get_exams()
    notes = get_notes()
    events = get_events()
    total_assignments = len(assignments)
    total_exams = len(exams)
    total_events = len(events)
    total_notes = len(notes)

    total_tasks, completed_tasks = get_task_counts()

    today = date.today()
    exam_list = []

    for exam in exams:
        exam_date = date.fromisoformat(exam[2])
        days_left = (exam_date - today).days

        exam_list.append({
            "id": exam[0],
            "subject": exam[1],
            "exam_date": exam[2],
            "days_left": days_left
        })

    return render_template(
        'index.html',
        tasks=tasks,
        assignments=assignments,
        timetable=timetable,
        exams=exam_list,
        total_tasks=total_tasks,
        completed_tasks=completed_tasks,
        notes=notes,
        events=events,
        total_assignments=total_assignments,
        total_exams=total_exams,
        total_events=total_events,
        total_notes=total_notes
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


@app.route('/add_assignment', methods=['POST'])
def add_assignment_route():
    title = request.form.get('title')
    due_date = request.form.get('due_date')

    if title and due_date:
        add_assignment(title, due_date)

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


@app.route('/add_exam', methods=['POST'])
def add_exam_route():
    subject = request.form.get('subject')
    exam_date = request.form.get('exam_date')

    if subject and exam_date:
        add_exam(subject, exam_date)

    return redirect('/')


@app.route('/delete_exam/<int:exam_id>')
def delete_exam_route(exam_id):
    delete_exam(exam_id)
    return redirect('/')



@app.route('/add_note', methods=['POST'])
def add_note_route():
    title = request.form.get('title')
    content = request.form.get('content')

    if title and content:
        add_note(title, content)

    return redirect('/')


@app.route('/delete_note/<int:note_id>')
def delete_note_route(note_id):
    delete_note(note_id)
    return redirect('/')

@app.route('/add_event', methods=['POST'])
def add_event_route():
    title = request.form.get('title')
    event_date = request.form.get('event_date')
    description = request.form.get('description')

    if title and event_date:
        add_event(title, event_date, description)

    return redirect('/')


@app.route('/delete_event/<int:event_id>')
def delete_event_route(event_id):
    delete_event(event_id)
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)


