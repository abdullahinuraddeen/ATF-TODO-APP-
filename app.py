
import streamlit as st
import sqlite3
from datetime import datetime

# APPLICATION SETTINGS
st.set_page_config(
    page_title="ATF To-Do Application",
    page_icon="✅",
    layout="centered"
)

# DATABASE CONNECTION
conn = sqlite3.connect("tasks.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT,
    completed INTEGER DEFAULT 0,
    created_at TEXT
)
""")
conn.commit()

# FUNCTIONS
def add_task(title, description):
    cursor.execute(
        """INSERT INTO tasks
        (title, description, completed, created_at)
        VALUES (?, ?, 0, ?)""",
        (title, description, datetime.now().strftime("%Y-%m-%d %H:%M"))
    )
    conn.commit()


def get_tasks():
    cursor.execute("SELECT * FROM tasks ORDER BY id DESC")
    return cursor.fetchall()


def update_task(task_id, title, description):
    cursor.execute(
        "UPDATE tasks SET title=?, description=? WHERE id=?",
        (title, description, task_id)
    )
    conn.commit()


def update_status(task_id, completed):
    cursor.execute(
        "UPDATE tasks SET completed=? WHERE id=?",
        (int(completed), task_id)
    )
    conn.commit()


def delete_task(task_id):
    cursor.execute("DELETE FROM tasks WHERE id=?", (task_id,))
    conn.commit()


# APPLICATION DESIGN
st.title("✅ ATF To-Do List Application")
st.subheader("ATF AI Challenge Team Project")

st.write(
    "Organize your activities, manage tasks "
    "and monitor your progress."
)

st.divider()

# ADD NEW TASK
st.header("➕ Add New Task")

with st.form("add_task_form"):
    title = st.text_input("Task title")
    description = st.text_area("Task description")

    submitted = st.form_submit_button("Add Task")

    if submitted:
        if title.strip():
            add_task(title.strip(), description.strip())
            st.success("Task added successfully!")
            st.rerun()
        else:
            st.warning("Please enter a task title.")

st.divider()

# DISPLAY TASKS
st.header("📋 My Tasks")

tasks = get_tasks()

total = len(tasks)
completed = sum(task[3] for task in tasks)
pending = total - completed

# TASK SUMMARY
col1, col2, col3 = st.columns(3)

col1.metric("Total Tasks", total)
col2.metric("Completed", completed)
col3.metric("Pending", pending)

if total > 0:
    st.progress(completed / total)

# FILTER TASKS
filter_option = st.selectbox(
    "Filter tasks",
    ["All Tasks", "Pending", "Completed"]
)

for task in tasks:
    task_id = task[0]
    task_title = task[1]
    task_description = task[2]
    is_completed = bool(task[3])
    created_at = task[4]

    if filter_option == "Pending" and is_completed:
        continue

    if filter_option == "Completed" and not is_completed:
        continue

    with st.container(border=True):
        st.write(f"**Task #{task_id}: {task_title}**")

        st.caption(f"Created: {created_at}")

        st.write(task_description or "No description")

        checked = st.checkbox(
            "Mark as completed",
            value=is_completed,
            key=f"status_{task_id}"
        )

        if checked != is_completed:
            update_status(task_id, checked)
            st.rerun()

        # EDIT TASK
        with st.expander("Edit task"):
            with st.form(f"edit_form_{task_id}"):
                new_title = st.text_input(
                    "Task title",
                    value=task_title,
                    key=f"title_{task_id}"
                )

                new_description = st.text_area(
                    "Description",
                    value=task_description or "",
                    key=f"description_{task_id}"
                )

                save = st.form_submit_button("Save Changes")

                if save:
                    if new_title.strip():
                        update_task(
                            task_id,
                            new_title.strip(),
                            new_description.strip()
                        )
                        st.success("Task updated!")
                        st.rerun()
                    else:
                        st.warning("Task title cannot be empty.")

        # DELETE TASK
        if st.button("Delete Task", key=f"delete_{task_id}"):
            delete_task(task_id)
            st.success("Task deleted!")
            st.rerun()

if total == 0:
    st.info("No tasks available. Add your first task!")

st.divider()

st.caption("ATF AI Challenge | Python and Streamlit Project")

import streamlit as st

st.divider()

st.title("ATF TODO APP - Practical Exercises")

st.write("Follow these 13 exercises step by step.")

exercises = [
    "Open and inspect the application",
    "Add a new task",
    "Edit an existing task",
    "Mark a task as completed",
    "Filter or view tasks",
    "Delete a test task",
    "Check the GitHub repository",
    "Check the published application",
    "Test task saving after refresh",
    "Prepare project screenshots",
    "Explain the technology used",
    "Practise your judge demonstration",
    "Complete the final testing record"
]

for i, exercise in enumerate(exercises, 1):
    st.subheader(f"Exercise {i}")
    st.write(exercise)
    st.checkbox(
        f"Mark Exercise {i} as completed",
        key=f"exercise_{i}"
    )

st.divider()

st.subheader("Download Exercise Guidelines")


import os

st.divider()
st.subheader("Download Exercise Guidelines")

pdf_path = os.path.join(
    os.path.dirname(__file__),
    "ATF_TODO_APP_Step_by_Step_Exercise_Guidelines.pdf"
)

if os.path.isfile(pdf_path):
    with open(pdf_path, "rb") as pdf_file:
        st.download_button(
            label="Download ATF Exercise Guidelines PDF",
            data=pdf_file,
            file_name="ATF_TODO_APP_Exercise_Guidelines.pdf",
            mime="application/pdf"
        )
else:
    st.warning("PDF not found. Check that it is uploaded beside app.py.")

