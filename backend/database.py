import sqlite3

DATABASE = 'portfolio.db'

def init_db():
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    
    c.execute('''CREATE TABLE IF NOT EXISTS profile
                 (id INTEGER PRIMARY KEY, name TEXT, title TEXT, bio TEXT, 
                  location TEXT, email TEXT, linkedin TEXT, github TEXT)''')
    
    c.execute('''CREATE TABLE IF NOT EXISTS skills
                 (id INTEGER PRIMARY KEY, category TEXT, name TEXT)''')
    
    c.execute('''CREATE TABLE IF NOT EXISTS experience
                 (id INTEGER PRIMARY KEY, title TEXT, company TEXT, 
                  start_date TEXT, end_date TEXT, description TEXT)''')
    
    c.execute('''CREATE TABLE IF NOT EXISTS projects
                 (id INTEGER PRIMARY KEY, title TEXT, description TEXT, 
                  tags TEXT, icon TEXT)''')
    
    c.execute('''CREATE TABLE IF NOT EXISTS messages
                 (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, 
                  email TEXT, message TEXT, created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)''')
    
    if c.execute('SELECT COUNT(*) FROM profile').fetchone()[0] == 0:
        c.execute('''INSERT INTO profile VALUES (1, 'Vivek Bagathariya', 
                     'Junior Software Engineer | Python | Data Science | Machine Learning',
                     'Highly motivated Junior Software Engineer with strong foundations in Python, Data Science, and Machine Learning.',
                     'Rajkot, Gujarat, India', 'your.email@example.com',
                     'https://linkedin.com/in/vivek-bagathariya-987445215', 
                     'https://github.com/vivekbagathariya')''')
        
        skills = [
            ('Programming', 'Python'), ('Programming', 'Java'), ('Programming', 'C++'),
            ('Data Science', 'Pandas'), ('Data Science', 'NumPy'), ('Data Science', 'Scikit-learn'),
            ('Web & Database', 'SQL'), ('Web & Database', 'REST APIs'),
            ('Tools', 'Git'), ('Tools', 'Docker')
        ]
        c.executemany('INSERT INTO skills (category, name) VALUES (?, ?)', skills)
        
        experience = [
            ('Junior Software Engineer', 'ICEBIT TECHNOLOGIES', '2025-01', 'Present',
             'Developed Python applications|Improved speed by 20%|Worked with Docker'),
            ('Data Science Intern', 'BrainyBeam Technologies', '2025-01', '2025-03',
             'Built ML models|Reduced errors by 30%|Created dashboards')
        ]
        c.executemany('INSERT INTO experience (title, company, start_date, end_date, description) VALUES (?, ?, ?, ?, ?)', experience)
        
        projects = [
            ('IoT Home Automation', 'Smart automation using sensors', 'IoT,MQTT,Cloud', 'fa-home'),
            ('Drone Delivery System', 'Autonomous drone with GPS', 'GPS,Video', 'fa-drone'),
            ('ML Model Development', 'Regression & classification', 'ML,Python', 'fa-brain')
        ]
        c.executemany('INSERT INTO projects (title, description, tags, icon) VALUES (?, ?, ?, ?)', projects)
    
    conn.commit()
    conn.close()

if __name__ == '__main__':
    init_db()
    print('Database initialized')
