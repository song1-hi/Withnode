from django.shortcuts import render
from links.models import ExternalLink

def home(request):
    channels = ExternalLink.objects.filter(category='Youtube')
    escapes = ExternalLink.objects.filter(category='Escape')
    return render(request, 'home.html', {
        'channels': channels,
        'escapes': escapes,
    })