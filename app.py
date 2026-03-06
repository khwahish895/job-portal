from flask import Flask, render_template, request, redirect, url_for
import sqlite3
import os
from werkzeug.utils import secure_filename

# Initialize Flask app
app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['ALLOWED_EXTENSIONS'] = {'pdf', 'doc', 'docx'}

# Ensure upload folder exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Database setup
def init_db():
    conn = sqlite3.connect('jobs.db')
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS jobs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            company TEXT NOT NULL,
            location TEXT NOT NULL,
            description TEXT NOT NULL
        )
    ''')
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
    conn.commit()
    conn.close()

init_db()

# Allowed file check
def allowed_file(filename):
    return '.' in filename and filename.rsplit('.',1)[1].lower() in app.config['ALLOWED_EXTENSIONS']

# Routes
@app.route('/')
def index():
    conn = sqlite3.connect('jobs.db')
    c = conn.cursor()
    c.execute("SELECT * FROM jobs")
    jobs = c.fetchall()
    conn.close()
    return render_template('index.html', jobs=jobs)

@app.route('/add_job', methods=['GET','POST'])
def add_job():
    if request.method == 'POST':
        title = request.form['title']
        company = request.form['company']
        location = request.form['location']
        description = request.form['description']

        conn = sqlite3.connect('jobs.db')
        c = conn.cursor()
        c.execute("INSERT INTO jobs (title, company, location, description) VALUES (?, ?, ?, ?)",
                  (title, company, location, description))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    return render_template('add_job.html')

@app.route('/apply/<int:job_id>', methods=['GET','POST'])
def apply(job_id):
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        file = request.files['resume']

        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            save_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(save_path)

            conn = sqlite3.connect('jobs.db')
            c = conn.cursor()
            c.execute("INSERT INTO applications (job_id, name, email, resume) VALUES (?, ?, ?, ?)",
                      (job_id, name, email, filename))
            conn.commit()
            conn.close()
            return render_template('success.html', name=name)

        return "Invalid file format. Only PDF, DOC, DOCX allowed."
    return render_template('apply.html', job_id=job_id)

if __name__ == '__main__':
    app.run(debug=True)
