# comments/urls.py
from django.urls import path
from .views import PostCommentListCreateView, CommentDetailView

app_name = 'comments'

urlpatterns = [
    path('posts/<slug:slug>/comments/', PostCommentListCreateView.as_view(), name='post-comments'),
    path('comments/<int:pk>/', CommentDetailView.as_view(), name='comment-detail'), #pk is the primary key of the comment
]