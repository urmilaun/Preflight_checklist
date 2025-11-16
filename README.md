Preflight Fullstack (Pretty UI)
-------------------------------
BACKEND:
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py runserver

FRONTEND:
cd frontend
npm install
npx tailwindcss init -p   # if needed
npm run dev
Open http://localhost:5173
