from django.db import models
class NewsPost(models.Model):
    title = models.CharField(max_length=200)              # 제목
    content = models.TextField()                            # 본문
    link = models.URLField(blank=True)                       # 원문 링크(선택 입력)
    created_at = models.DateTimeField(auto_now_add=True)     # 작성일 자동 기록

    def __str__(self):
        return self.title