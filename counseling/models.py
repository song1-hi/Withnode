from django.db import models
from django.contrib.auth.models import User

class Expert(models.Model):
    name = models.CharField(max_length=50)                              # 전문가 이름
    specialty = models.CharField(max_length=100)                          # 전문 분야 (예: 취업 상담, 심리 상담)
    bio = models.TextField(blank=True)                                     # 소개
    photo = models.ImageField(upload_to='expert_photos/', blank=True, null=True)  # 프로필 사진

    def __str__(self):
        return f"{self.name} ({self.specialty})"

class Reservation(models.Model):
    expert = models.ForeignKey(Expert, on_delete=models.CASCADE, related_name='reservations')  # 어느 전문가에게
    applicant = models.ForeignKey(User, on_delete=models.CASCADE)          # 신청자 (로그인 사용자)
    preferred_date = models.DateField()                                     # 희망 날짜
    preferred_time = models.TimeField()                                     # 희망 시간
    message = models.TextField(blank=True)                                   # 상담 요청 내용
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.applicant.username} → {self.expert.name} ({self.preferred_date})"