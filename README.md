🍽️ What is MyFood

A Django-based intelligent food recommendation system that uses a trained machine learning model to suggest foods based on user-selected ingredients and preferences.

The goal of this project is to demonstrate how machine learning can be integrated into a real-world web application using Django.

📌 Overview

Users select available ingredients or food preferences, and the system processes this input through a trained ML model to return the most relevant food suggestions.

The system is fully backend-driven and designed to be extendable into a modern API or full-stack application.

🚀 Key Features
🧠 Machine Learning–based food recommendation engine
🍱 Ingredient-based input system
⚙️ Django modular architecture (clean app separation)
🗃️ Pretrained model integration (food_model.pkl)
🧩 Easy retraining pipeline (create_and_train_model.py)
🧑‍💻 Django Admin support
📦 Ready for REST API expansion
🗄️ SQLite database for quick setup
🎨 Template-based frontend rendering
🧠 System Workflow
User selects ingredients or preferences via UI
Django backend processes the request
Input is transformed into model-compatible features
Machine Learning model predicts suitable food items
Results are returned and rendered in templates

🏗️ Tech Stack

Backend

Django (Python)

Machine Learning

Scikit-learn (or custom ML pipeline)
Pickle-based model serialization

Frontend

HTML / CSS / JavaScript (Django Templates)

Database

SQLite (default development database)

📁 Project Structure
What_is_myfood/
│
├── config/                  # Django project configuration
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   ├── wsgi.py
│
├── Food/                    # Main application
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   ├── apps.py
│   ├── create_and_train_model.py
│   ├── templates/
│   └── migrations/
│
├── Model/
│   └── food_model.pkl       # Trained ML model
│
├── static/                  # Static assets (CSS/JS/images)
├── Templates/               # Base HTML templates
│   └── _base.html
│
├── db.sqlite3               # SQLite database
├── manage.py
├── requirements.txt
├── package.json             # (Frontend tooling if used)
└── package-lock.json

⚙️ Installation
1. Clone repository
git clone https://github.com/your-username/What_is_myfood.git
cd What_is_myfood
2. Create virtual environment
python -m venv venv

Activate it:

Windows:
venv\Scripts\activate
Linux / Mac:
source venv/bin/activate
3. Install dependencies
pip install -r requirements.txt
4. Apply migrations
python manage.py migrate
5. Run development server
python manage.py runserver

🧪 Model Training (Optional)

To retrain the recommendation model:

python Food/create_and_train_model.py

This will regenerate:

Model/food_model.pkl

📊 Project Highlights
Clean separation between ML logic and Django app

Lightweight architecture suitable for scaling

Easy model replacement without touching core backend

Designed for future API conversion (DRF-ready)

🔮 Future Improvements

🔗 Django REST Framework API layer

⚛️ React / Next.js frontend integration

👤 User profiles & history-based recommendations

📈 Improved ML model (hybrid recommendation system)

☁️ Cloud deployment (Render / AWS / Vercel)

📊 Analytics dashboard for food trends

⚠️ Notes
This project is currently in development stage
Uses SQLite for simplicity (not production database)
Frontend is minimal and template-based
Model quality depends on training dataset

👨‍💻 Developer

Project by: Mahdi sayyadi
Focused on Backend Development & Machine Learning Integration
