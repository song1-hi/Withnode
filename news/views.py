from django.shortcuts import render
from .models import NewsPost

def news_list(request):
    posts = NewsPost.objects.all().order_by('-created_at')
    return render(request, 'news/news_list.html', {'posts': posts})