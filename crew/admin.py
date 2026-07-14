from django.contrib import admin
from .models import CrewApplication

@admin.register(CrewApplication)
class CrewApplicationAdmin(admin.ModelAdmin):
    list_display = ('name', 'contact', 'created_at', 'crew')
    search_fields = ('name', 'contact','crew__title')
    list_filter = ('crew', 'created_at',)