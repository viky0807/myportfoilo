# Full-Stack Portfolio

React + Flask + SQLite portfolio application.

## Setup

### Backend
```bash
cd backend
pip install -r requirements.txt
python app.py
```

Backend runs on http://localhost:5000

### Frontend
```bash
cd frontend
npm install
npm start
```

Frontend runs on http://localhost:3000

## Structure

- `backend/` - Flask API + SQLite database
- `frontend/` - React application
- Database auto-initializes with resume data

## API Endpoints

- GET `/api/profile` - Get profile info
- GET `/api/skills` - Get all skills
- GET `/api/experience` - Get work experience
- GET `/api/projects` - Get projects
- POST `/api/contact` - Submit contact form

## Database

SQLite database with tables:
- profile
- skills
- experience
- projects
- messages
