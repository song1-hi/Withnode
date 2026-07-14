from django.contrib import admin
from .models import Expert, Reservation

@admin.register(Expert)
class ExpertAdmin(admin.ModelAdmin):
    list_display = ('name', 'specialty')

@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ('applicant', 'expert', 'preferred_date', 'preferred_time', 'created_at')
    list_filter = ('expert', 'preferred_date')
    search_fields = ('applicant__username', 'expert__name')