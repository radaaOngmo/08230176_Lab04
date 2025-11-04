
from django.shortcuts import render
from .models import LearningJourney, AboutMe

# Index page view
def index(request):
    journey = LearningJourney.objects.all()
    return render(request, 'index.html', {'journey': journey})

# About me page view
def about_me(request):
    me = AboutMe.objects.first()  # assuming only one entry
    return render(request, 'aboutMe.html', {'me': me})