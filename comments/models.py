# comments/models.py
from django.db import models
from django.conf import settings
from content.models import Post

User = settings.AUTH_USER_MODEL


class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments')
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='comments')
    parent = models.ForeignKey(
        'self', on_delete=models.CASCADE, #self-referential foreign key to allow replies to comments. It allows a comment to have a parent comment, enabling threaded discussions.
        null=True, blank=True, related_name='replies',default=None
    )
    body = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.author} on {self.post}"