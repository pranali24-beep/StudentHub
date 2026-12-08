import sqlite3

def create_database():
    conn = sqlite3.connect("studenthub.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            completed INTEGER DEFAULT 0
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS assignments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            due_date TEXT
        )
    """)
    # Create Timetable Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS timetable (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            subject TEXT NOT NULL,
            day TEXT NOT NULL,
            start_time TEXT NOT NULL,
            end_time TEXT NOT NULL
        )
    """)
    

    conn.commit()
    conn.close()


def add_task(title):
    conn = sqlite3.connect("studenthub.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO tasks (title) VALUES (?)",
        (title,)
    )

    conn.commit()
    conn.close()
def get_tasks():
    conn = sqlite3.connect("studenthub.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM tasks")

    tasks = cursor.fetchall()

    conn.close()

    return tasks
def complete_task(task_id):
    conn = sqlite3.connect("studenthub.db")
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE tasks SET completed = 1 WHERE id = ?",
        (task_id,)
    )

    conn.commit()
    conn.close()

if __name__ == "__main__":
    create_database()
    print("Database created successfully!")

def get_task_counts():
    conn = sqlite3.connect("studenthub.db")
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM tasks")
    total_tasks = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM tasks WHERE completed = 1")
    completed_tasks = cursor.fetchone()[0]

    conn.close()

    return total_tasks, completed_tasks

def delete_task(task_id):
    conn = sqlite3.connect("studenthub.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM tasks WHERE id = ?",
        (task_id,)
    )

    conn.commit()
    conn.close()

def add_assignment(title, due_date):
    conn = sqlite3.connect("studenthub.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO assignments (title, due_date) VALUES (?, ?)",
        (title, due_date)
    )

    conn.commit()
    conn.close()

def get_assignments():
    conn = sqlite3.connect("studenthub.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM assignments ORDER BY due_date ASC"
    )

    assignments = cursor.fetchall()

    conn.close()

    return assignments
def delete_assignment(assignment_id):
    conn = sqlite3.connect("studenthub.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM assignments WHERE id = ?",
        (assignment_id,)
    )

    conn.commit()
    conn.close()

def add_timetable(subject, day, start_time, end_time):
    conn = sqlite3.connect("studenthub.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO timetable (subject, day, start_time, end_time) VALUES (?, ?, ?, ?)",
        (subject, day, start_time, end_time)
    )

    conn.commit()
    conn.close()

def get_timetable():
    conn = sqlite3.connect("studenthub.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM timetable
        ORDER BY
        CASE day
            WHEN 'Monday' THEN 1
            WHEN 'Tuesday' THEN 2
            WHEN 'Wednesday' THEN 3
            WHEN 'Thursday' THEN 4
            WHEN 'Friday' THEN 5
            WHEN 'Saturday' THEN 6
            WHEN 'Sunday' THEN 7
        END,
        start_time ASC
    """)

    timetable = cursor.fetchall()
    conn.close()

    return timetable

def delete_timetable(timetable_id):
    conn = sqlite3.connect("studenthub.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM timetable WHERE id = ?",
        (timetable_id,)
    )

    conn.commit()
    conn.close()