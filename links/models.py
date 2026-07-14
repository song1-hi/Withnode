from django.db import models

class ExternalLink(models.Model):
    CATEGORY_CHOICES = [
        ('Youtube', '유튜브'),
        ('Escape', '방탈출 게임'),
        ('etc', '기타')
    ]
    title = models.CharField(max_length=200)
    url = models.URLField()
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    description = models.TextField(blank=True)
    created_at = models.DateField(auto_now_add=True)
    image_url = models.URLField(blank=True)

    def __str__(self):
        return f"[{self.get_category_display()}] {self.title}"
