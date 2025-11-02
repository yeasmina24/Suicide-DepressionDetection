# Suicide & Depression Detection

A **web-based platform** built with **Django** to assess suicide and depression risk based on user input. This project provides mental health resources, personalized suggestions, and assessment tools to support users.

---

## 🔹 Features

- **Home Page**: Introduction and resources for mental health support.
- **About Page**: Information about the team and their roles.
- **Services Page**: Highlights available mental health services.
- **Assessment Page**: Users can input text to receive a risk evaluation.
- **Personalized Suggestions**: Recommendations based on assessment results.
- **Responsive Design**: Mobile and desktop friendly.
- **Animated Elements**: Engaging UI for better user experience.

---

## 🛠 Technology Stack

- **Backend**: Django 5.2.7
- **Frontend**: HTML5, CSS3, JavaScript
- **Machine Learning**: TF-IDF Vectorizer + Logistic Regression
- **Database**: SQLite (default)
- **Deployment**: Render.com (or any cloud hosting service)

---

## 📂 Project Structure

suicide_detection_project/
│
├── detection/ # Django app
│ ├── init.py
│ ├── admin.py
│ ├── apps.py
│ ├── models.py
│ ├── views.py
│ ├── urls.py
│ ├── tfidf_vectorizer.joblib # ML vectorizer model
│ ├── logistic_regression_model.joblib # ML classifier model
│ ├── static/detection/ # Static files
│ │ ├── styles.css
│ │ ├── animation.js
│ │ └── image.png
│ └── templates/detection/ # HTML templates
│ ├── home.html
│ ├── about.html
│ ├── services.html
│ └── assess.html
│
├── suicide_detection_project/ # Project configuration
│ ├── init.py
│ ├── settings.py
│ ├── urls.py
│ └── wsgi.py
│
├── manage.py # Django management script
├── requirements.txt # Python dependencies
└── README.md # Project documentation