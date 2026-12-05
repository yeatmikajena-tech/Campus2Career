import sqlite3
from pathlib import Path

DB_NAME = Path(__file__).parent / "campus2career.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS student_profiles (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT,
            branch TEXT,
            cgpa REAL,
            skills TEXT,
            resume_text TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


def save_student(name, email, branch, cgpa, skills, resume_text=""):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO student_profiles
        (name, email, branch, cgpa, skills, resume_text)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (name, email, branch, cgpa, skills, resume_text))

    conn.commit()
    conn.close()


def get_students():
    conn = get_connection()

    cursor = conn.cursor()
    cursor.execute("""
        SELECT id, name, email, branch, cgpa, skills, created_at
        FROM student_profiles
        ORDER BY id DESC
    """)

    rows = cursor.fetchall()
    conn.close()

    return rows


def get_student_count():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM student_profiles")
    count = cursor.fetchone()[0]

    conn.close()
    return count