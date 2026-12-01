from django.shortcuts import render

from content.models import Category
from .serializers import CategorySerializer, PostSerializer
from django.shortcuts import get_object_or_404
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAdminUser,IsAuthenticated
from rest_framework import status
from content.models import Post


# Create your views here.
class CategoryListView(APIView):
    permission_classes = [AllowAny]  # Allow unrestricted access
    def get(self, request):
        categories = Category.objects.all()
        if not categories.exists():
            return Response({"message": "No categories found."}, status=status.HTTP_404_NOT_FOUND)
        serializer = CategorySerializer(categories, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
class CreateCategoryView(APIView):
    permission_classes = [IsAdminUser]  # Allow unrestricted access
    def post(self, request):
        serializer = CategorySerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            serializer.save()
            return Response({"message": "Category created successfully.", "category": serializer.data}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def delete(self, request, slug,):
        try:
            category = Category.objects.get(slug=slug)
        except Category.DoesNotExist:
            return Response({"message": "Category not found."}, status=status.HTTP_404_NOT_FOUND)

        category.delete()
        return Response({"message": "Category deleted successfully."}, status=status.HTTP_200_OK)
       

    def put(self, request,slug):
        try:
            category = Category.objects.get(slug=slug)
        except Category.DoesNotExist:
            return Response({"message": "Category not found."}, status=status.HTTP_404_NOT_FOUND)

        serializer = CategorySerializer(category, data=request.data, partial=True)
        if serializer.is_valid(raise_exception=True):
            serializer.save()
            return Response({"message": "Category updated successfully.", "category": serializer.data}, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



# Post views
class PostListView(APIView):
    permission_classes = [AllowAny]  # Allow unrestricted access

    def get(self, request):
        posts = Post.objects.filter(status='published').select_related('author', 'category')

        #  this will filter posts by category if a category slug is provided in the query parameters
        category_slug = request.query_params.get('category')
        if category_slug:
            posts = posts.filter(category__slug=category_slug)

        serializer = PostSerializer(posts, many=True, context={'request': request})
        return Response(serializer.data, status=status.HTTP_200_OK)


class PostDetailView(APIView):
    permission_classes = [AllowAny]

    def get(self, request, slug):
        post = Post.objects.get(slug=slug, status='published')
        if not post:
            return Response({"message": "Post not found."}, status=status.HTTP_404_NOT_FOUND)
        serializer = PostSerializer(post, context={'request': request})
        return Response(serializer.data, status=status.HTTP_200_OK)



#only admin can create, update, delete
class CreatePostView(APIView):
    permission_classes = [IsAuthenticated]  # Only admin users can access this view

    def post(self, request):
        serializer = PostSerializer(data=request.data, context={'request': request})
        serializer.is_valid(raise_exception=True)
        serializer.save(author=request.user)  # author
        return Response(
            {"message": "Post created successfully.", "post": serializer.data},
            status=status.HTTP_201_CREATED,
        )

    def patch(self, request, slug):
        post = Post.objects.filter(slug=slug, author=request.user).first()
        if post is None:
            return Response(
            {"message": "Post not found or you don't have permission to edit it."},
            status=status.HTTP_404_NOT_FOUND,
        )
        serializer = PostSerializer(post, data=request.data, partial=True, context={'request': request})
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(
            {"message": "Post updated successfully.", "post": serializer.data},
            status=status.HTTP_200_OK,
            )

    def delete(self, request, slug):
        post = Post.objects.filter(slug=slug, author=request.user).first()
        if post is None:
            return Response(
            {"message": "Post not found or you don't have permission to edit it."},
            status=status.HTTP_404_NOT_FOUND,
            )
        post.delete()
        return Response({"message": "Post deleted successfully."}, status=status.HTTP_200_OK)