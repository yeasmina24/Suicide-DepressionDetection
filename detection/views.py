from django.shortcuts import render
from django.conf import settings
import joblib
import os

# Load ML models
vectorizer_path = os.path.join(settings.BASE_DIR, 'detection', 'tfidf_vectorizer.joblib')
model_path = os.path.join(settings.BASE_DIR, 'detection', 'logistic_regression_model.joblib')

vectorizer = joblib.load(vectorizer_path)
classifier = joblib.load(model_path)

def home(request):
    return render(request, 'detection/home.html')

def about(request):
    team_members = [
        {'name': 'Dr. Ayesha Rahman', 'role': 'Psychologist'},
        {'name': 'Mr. Rajesh Kumar', 'role': 'Data Scientist'},
        {'name': 'Ms. Neha Singh', 'role': 'Counselor'},
    ]
    return render(request, 'detection/about.html', {'team_members': team_members})

def services(request):
    services_list = [
        {'title': '24/7 Helpline', 'description': 'Immediate support from trained professionals anytime.'},
        {'title': 'Counseling Sessions', 'description': 'Book online therapy and counseling sessions with certified experts.'},
        {'title': 'Resources', 'description': 'Access mental health articles, guides, and self-help tools.'},
        {'title': 'Community Support', 'description': 'Join support groups to share experiences and get support.'},
        {'title': 'Self-Help Tools', 'description': 'Interactive exercises and activities to improve mental wellbeing.'},
    ]
    return render(request, 'detection/services.html', {'services_list': services_list})

def assess(request):
    result = None
    suggestion = None
    user_input = ''
    if request.method == 'POST':
        user_input = request.POST.get('userInput', '')
        vect_input = vectorizer.transform([user_input])
        prediction = classifier.predict(vect_input)[0]

        if prediction == 1:
            result = "High Risk (Suicidal/Depressed)"
            suggestion = ("Please contact a helpline immediately and talk to a counselor. "
                          "Take water and breathe deeply. You are not alone.")
        else:
            result = "Low Risk (Non-Suicidal)"
            suggestion = ("You seem okay. Keep a positive mindset, engage in activities you love, "
                          "and talk to someone if stressed.")

    return render(request, 'detection/assess.html', {
        'result': result,
        'suggestion': suggestion,
        'user_input': user_input
    })
