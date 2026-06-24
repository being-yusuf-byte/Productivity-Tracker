import streamlit as st
import pandas as pd
import sqlite3

# Database setup
conn = sqlite3.connect('productivity.db')
c = conn.cursor()
c.execute('''CREATE TABLE IF NOT EXISTS workflows 
             (task_id INTEGER PRIMARY KEY, task_name TEXT, user_id INTEGER, 
              timestamp DATETIME, UNIQUE(task_name, timestamp))''')
conn.commit()

st.title("📊 Task & Productivity Data Tracker")

# Form to input tasks
with st.form("task_form"):
    task = st.text_input("Task Name")
    user = st.number_input("User ID", min_value=1)
    time = st.text_input("Timestamp (YYYY-MM-DD HH:MM:SS)")
    submit = st.form_submit_button("Add Task")

    if submit:
        try:
            c.execute("INSERT INTO workflows (task_name, user_id, timestamp) VALUES (?,?,?)", (task, user, time))
            conn.commit()
            st.success("Task Added Successfully!")
        except sqlite3.IntegrityError:
            st.error("Error: Duplicate entry detected! Integrity constraint triggered.")

# Show Data
st.subheader("Current Productivity Logs")
df = pd.read_sql("SELECT * FROM workflows", conn)
st.dataframe(df)