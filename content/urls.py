from django.urls import path
from .views import CategoryListView,CreateCategoryView, CreatePostView, PostDetailView, PostListView

app_name = 'content'

urlpatterns = [
    path('categories/', CategoryListView.as_view(), name='category-list'),
    path('categories/create/', CreateCategoryView.as_view(), name='create-category'),
    path('categories/<str:slug>/', CreateCategoryView.as_view(), name='create-category'),

    # Post
    path('posts/', PostListView.as_view(), name='post-list'),
    path('posts/create/', CreatePostView.as_view(), name='create-post'),
    path('posts/<slug:slug>/', PostDetailView.as_view(), name='post-detail'),
    path('posts/manage/<slug:slug>/', CreatePostView.as_view(), name='post-manage'),
]
    