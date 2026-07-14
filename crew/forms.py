from django import forms
from .models import CrewApplication

class CrewApplicationForm(forms.ModelForm):
    class Meta:
        model = CrewApplication
        fields = ['crew', 'name', 'contact', 'motivation']
        widgets = {
            'crew': forms.Select(attrs={'class':'form-select'}),
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'contact': forms.TextInput(attrs={'class':'form-control'}),
            'motivation': forms.Textarea(attrs={'class': 'form-control', 'rows': 4})
        }