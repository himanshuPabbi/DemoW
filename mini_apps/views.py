import requests
from django.shortcuts import render, redirect
from .models import Project, Task, ShortLink

def dashboard(request):
    projects = Project.objects.all()
    # Weather Logic
    api_key = "your_openweather_api_key" # Use env var in production
    city = "London"
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    weather_data = requests.get(url).json()
    
    context = {
        'projects': projects,
        'weather': weather_data.get('main', {}).get('temp', 'N/A'),
        'city': city
    }
    return render(request, 'dashboard.html', context)

def redirect_url(request, code):
    link = ShortLink.objects.get(short_code=code)
    return redirect(link.original_url)