from django.shortcuts import render
from .models import ExternalLink

def link_list(request):
    youtube_links = ExternalLink.objects.filter(category='Youtube')
    escape_links = ExternalLink.objects.filter(category='Escape')

    for link in youtube_links:
        video_id = ''
        if 'watch?v=' in link.url:
            video_id = link.url.split('watch?v=')[1].split('&')[0]
        elif 'youtu.be/' in link.url:
            video_id = link.url.split('youtu.be/')[1].split('?')[0]
        link.video_id = video_id

    return render(request, 'links/link_list.html', {
        'youtube_links': youtube_links,
        'escape_links': escape_links,
    })