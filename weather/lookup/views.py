from django.shortcuts import render

def home(request):
  import json
  import requests
  
  api_request = requests.get("https://www.airnowapi.org/aq/observation/zipCode/current/?format=application/json&zipCode=98121&distance=25&API_KEY=817F68AD-E45B-4C88-91C6-0B82877F1524")
  
  try:
    api = json.loads(api_request.content)
  except Exception as e:
    api = "Error..."
  #https://www.airnowapi.org/aq/observation/zipCode/current/?format=application/json&zipCode=98121&distance=25&API_KEY=817F68AD-E45B-4C88-91C6-0B82877F1524
  return render(request, 'home.html', {'api': api})

def about(request):
  return render(request, 'about.html', {})

