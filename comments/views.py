# comments/views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, IsAuthenticatedOrReadOnly
from rest_framework import status

from content.models import Post
from .models import Comment
from .serializers import CommentSerializer


class PostCommentListCreateView(APIView):
    permission_classes = [IsAuthenticatedOrReadOnly]  # Allow authenticated users to create comments, but allow anyone to view comments

    def get(self, request, slug):
        post = Post.objects.filter(slug=slug, status='published').first()
        if post is None:
            return Response({"message": "Post not found."}, status=status.HTTP_404_NOT_FOUND)

        # only top-level comments (parent=None) are fetched, and their authors are selected to avoid additional queries
    
        comments = Comment.objects.filter(post=post, parent=None).select_related('author')
        serializer = CommentSerializer(comments, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request, slug):
        post = Post.objects.filter(slug=slug, status='published').first()
        if post is None:
            return Response({"message": "Post not found."}, status=status.HTTP_404_NOT_FOUND)

        serializer = CommentSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(post=post, author=request.user)
        return Response(
            {"message": "Comment added successfully.", "comment": serializer.data},
            status=status.HTTP_201_CREATED,
        )


class CommentDetailView(APIView):
    permission_classes = [IsAuthenticated]

    def get_comment(self, request, pk):
        comment = Comment.objects.filter(pk=pk).first()
        if comment is None:
            return None, Response({"message": "Comment not found."}, status=status.HTTP_404_NOT_FOUND)
        # Check if the user is the author of the comment or an admin
        if comment.author != request.user and not request.user.is_superuser:
            return None, Response(
                {"message": "You do not have permission to modify this comment."},
                status=status.HTTP_403_FORBIDDEN,
            )
        return comment, None

    def patch(self, request, pk):
        comment, error = self.get_comment(request, pk)
        if error:
            return error
        serializer = CommentSerializer(comment, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({"message": "Comment updated successfully.", "comment": serializer.data})

    def delete(self, request, pk):
        comment, error = self.get_comment(request, pk)
        if error:
            return error
        if not comment:
            return Response({"message": "Comment not found."}, status=status.HTTP_404_NOT_FOUND)
        comment.delete()
        return Response({"message": "Comment deleted successfully."}, status=status.HTTP_204_NO_CONTENT)