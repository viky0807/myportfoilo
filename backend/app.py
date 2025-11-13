from flask import Flask, jsonify, request, g
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app)

DATABASE = 'portfolio.db'

def get_db():
    db = getattr(g, '_database', None)
    if db is None:
        db = g._database = sqlite3.connect(DATABASE)
        db.row_factory = sqlite3.Row
    return db

@app.teardown_appcontext
def close_connection(exception):
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()

@app.route('/api/profile')
def get_profile():
    db = get_db()
    profile = db.execute('SELECT * FROM profile WHERE id = 1').fetchone()
    return jsonify(dict(profile))

@app.route('/api/skills')
def get_skills():
    db = get_db()
    skills = db.execute('SELECT * FROM skills').fetchall()
    return jsonify([dict(row) for row in skills])

@app.route('/api/experience')
def get_experience():
    db = get_db()
    exp = db.execute('SELECT * FROM experience ORDER BY start_date DESC').fetchall()
    return jsonify([dict(row) for row in exp])

@app.route('/api/projects')
def get_projects():
    db = get_db()
    projects = db.execute('SELECT * FROM projects').fetchall()
    return jsonify([dict(row) for row in projects])

@app.route('/api/contact', methods=['POST'])
def contact():
    data = request.json
    db = get_db()
    db.execute('INSERT INTO messages (name, email, message) VALUES (?, ?, ?)',
               (data['name'], data['email'], data['message']))
    db.commit()
    return jsonify({'success': True})

if __name__ == '__main__':
    app.run(debug=True, port=5001)
