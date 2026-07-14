from django.shortcuts import render
from .models import Clublist

def club_list(request):
    posts = Clublist.objects.all().order_by('-created_at')
    return render(request, 'clubs/club_list.html', {'posts': posts})