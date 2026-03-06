import sqlite3

# Connect to jobs.db (it will create the file if it doesn't exist)
conn = sqlite3.connect('jobs.db')
c = conn.cursor()

# Create jobs table
c.execute('''
    CREATE TABLE IF NOT EXISTS jobs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        company TEXT NOT NULL,
        location TEXT NOT NULL,
        description TEXT NOT NULL
    )
''')

# Create applications table
c.execute('''
    CREATE TABLE IF NOT EXISTS applications (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        job_id INTEGER NOT NULL,
        name TEXT NOT NULL,
        email TEXT NOT NULL,
        resume TEXT NOT NULL,
        FOREIGN KEY(job_id) REFERENCES jobs(id)
    )
''')

# Prepopulate jobs
jobs = [
    ('Software Developer', 'ABC Tech', 'New Delhi', 'Develop and maintain web applications.'),
    ('Data Analyst', 'XYZ Analytics', 'Mumbai', 'Analyze data and create reports for clients.'),
    ('Frontend Developer', 'WebWorks', 'Bangalore', 'Build responsive and interactive UI for web apps.')
]

c.executemany("INSERT INTO jobs (title, company, location, description) VALUES (?, ?, ?, ?)", jobs)

conn.commit()
conn.close()

print("jobs.db created and prepopulated with sample jobs!")
