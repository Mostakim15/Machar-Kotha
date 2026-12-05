from django.urls import path
from .views import CategoryListView,CreateCategoryView, CreatePostView, ManageCategoryView, PostDetailView, PostListView, PostManageView

app_name = 'content'

urlpatterns = [
    path('categories/', CategoryListView.as_view(), name='category-list'),
    path('categories/create/', CreateCategoryView.as_view(), name='create-category'),
    path('categories/manage/<str:slug>/', ManageCategoryView.as_view(), name='manage-category'),

    # Post
    path('posts/', PostListView.as_view(), name='post-list'),
    path('posts/create/', CreatePostView.as_view(), name='create-post'),
    path('posts/<slug:slug>/', PostDetailView.as_view(), name='post-detail'),
    path('posts/manage/<slug:slug>/', PostManageView.as_view(), name='post-manage'),
]
    