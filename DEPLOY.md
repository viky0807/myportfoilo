# Deployment Guide

## Option 1: Vercel (Recommended - Free)

### Setup:
1. Install Vercel CLI: `npm i -g vercel`
2. Login: `vercel login`
3. Deploy: `vercel`

### Update API URL:
Change in `frontend/src/App.js` and `frontend/src/components/Contact.js`:
```js
const API = 'https://your-app.vercel.app/api';
```

## Option 2: Render (Free)

### Backend:
1. Go to https://render.com
2. New Web Service
3. Connect GitHub repo
4. Build: `cd backend && pip install -r requirements.txt`
5. Start: `python app.py`
6. Port: 5001

### Frontend:
1. New Static Site
2. Build: `cd frontend && npm install && npm run build`
3. Publish: `frontend/build`

### Update API URL to Render backend URL

## Option 3: Railway (Free tier)

1. Go to https://railway.app
2. New Project → Deploy from GitHub
3. Add both services (backend + frontend)
4. Update API URLs

## Option 4: Netlify + Heroku

### Frontend (Netlify):
1. Go to https://netlify.com
2. Drag & drop `frontend/build` folder
3. Or connect GitHub repo

### Backend (Heroku):
1. Install Heroku CLI
2. `heroku create`
3. `git push heroku main`

## Build Frontend:
```bash
cd frontend
npm run build
```

## Environment Variables:
Set `FLASK_ENV=production` for backend
