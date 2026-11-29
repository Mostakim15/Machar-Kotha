from django.urls import path
from .views import CategoryListView,CreateCategoryView

app_name = 'content'

urlpatterns = [
    path('categories/', CategoryListView.as_view(), name='category-list'),
    path('categories/create/', CreateCategoryView.as_view(), name='create-category'),
    path('categories/<str:slug>/', CreateCategoryView.as_view(), name='create-category'),
]
    