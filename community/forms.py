from django import forms
from .models import Post, Comment
from .filters import contains_bad_word

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'content', 'image']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'content': forms.Textarea(attrs={'class': 'form-control', 'rows': 6}),
            'image': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['content']
        widgets = {
            'content': forms.Textarea(attrs={'class': 'form-control', 'rows': 2, 'placeholder': '댓글을 입력하세요'})
        }
        
    def clean_content(self):
        content = self.cleaned_data['content']
        if contains_bad_word(content):
            raise forms.ValidationError('부적절한 표현이 포함되어 있어 댓글 등록이 불가합니다.')
        return content