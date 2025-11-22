🎬 Movie Ticket Booking Backend (Django + DRF + JWT)

A complete backend system for movie ticket booking built with Python, Django, Django REST Framework, JWT Authentication, and Swagger documentation.

This project is created as part of a Backend Developer Internship Assignment.

🚀 Features
🔐 Authentication

User Signup

JWT Login (access + refresh token)

🎥 Movies & Shows

List movies

List shows for a specific movie

🎟 Booking System

Book a seat

Prevent double booking

Prevent overbooking

Cancel booking

List user bookings

📘 API Documentation

Swagger UI available at:

/swagger/

📦 Tech Stack

Python 3

Django 5

Django REST Framework

SimpleJWT

Swagger (drf-yasg)

SQLite

⚙️ Setup Instructions
1️⃣ Clone the Repository
git clone https://github.com/<your-username>/movie-booking-backend.git
cd movie-booking-backend

2️⃣ Create Virtual Environment
python -m venv .venv


Activate:

Windows

.venv\Scripts\activate

3️⃣ Install Dependencies
pip install -r requirements.txt

4️⃣ Configure Environment Variables

Create .env file:

SECRET_KEY=<your-secret-key>
DEBUG=True

5️⃣ Apply Migrations
python manage.py migrate

6️⃣ Load Sample Data (optional)
python manage.py loaddata sample_data.json

7️⃣ Run the Server
python manage.py runserver


API will be available at:

http://127.0.0.1:8000/


Swagger Docs:

http://127.0.0.1:8000/swagger/

🔑 Authentication (JWT)
Login URL:
POST /login/


Response:

{
  "access": "your_access_token",
  "refresh": "your_refresh_token"
}


Use in headers:

Authorization: Bearer <access_token>

📂 Sample Data Included

The project includes:

3 sample users (admin + 2 users)

5 movies

10 shows

5 bookings

Loaded using:

python manage.py loaddata sample_data.json

📝 License

Free to use.