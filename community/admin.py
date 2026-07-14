# community/admin.py
from django.contrib import admin
from .models import Post, Comment, Like

admin.site.register(Like)

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'created_at')
    search_fields = ('title', 'content')
    list_filter = ('created_at',)

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('post', 'author', 'content_preview', 'created_at')
    search_fields = ('content', 'author__username')
    list_filter = ('created_at',)
    actions = ['delete_selected']   # 여러 개 선택해서 한번에 삭제

    def content_preview(self, obj):
        return obj.content[:30]
    content_preview.short_description = '내용'