from django.contrib import admin
from .models import Comment

# Register your models here.
@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('id', 'post', 'author', 'parent', 'body', 'created_at', 'updated_at')
    list_filter = ('created_at', 'updated_at')
    search_fields = ('body', 'author__username', 'post__title')
