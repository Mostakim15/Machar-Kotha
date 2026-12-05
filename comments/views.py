# comments/views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, IsAuthenticatedOrReadOnly
from rest_framework import status

from content.models import Post
from .models import Comment
from .serializers import CommentSerializer

from drf_spectacular.utils import extend_schema, OpenApiResponse



class PostCommentListCreateView(APIView):
    permission_classes = [IsAuthenticatedOrReadOnly]  # Allow authenticated users to create comments, but allow anyone to view comments

    @extend_schema(
        responses=CommentSerializer(many=True),
        description="Get all top-level comments (with replies) of a post.",
        tags=['Comments'],
    )

    def get(self, request, slug):
        post = Post.objects.filter(slug=slug, status='published').first()
        if post is None:
            return Response({"message": "Post not found."}, status=status.HTTP_404_NOT_FOUND)

        # only top-level comments (parent=None) are fetched, and their authors are selected to avoid additional queries
    
        comments = Comment.objects.filter(post=post, parent=None).select_related('author')
        serializer = CommentSerializer(comments, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


    @extend_schema( #this is help for swagger documentation. It defines the schema for the POST request to add a comment to a post. It specifies that the request body should be in the format of the CommentSerializer, and it also defines the possible responses, including a 201 response with the CommentSerializer and a 404 response if the post is not found. The description provides additional context about how to use the endpoint, specifically mentioning that sending a `parent` (comment id) allows for replying to an existing comment.
        request=CommentSerializer,
        responses={201: CommentSerializer, 404: OpenApiResponse(description="Post not found")},
        description="Add a comment. Send `parent` (comment id) to reply.",
        tags=['Comments'],
    )

    def post(self, request, slug):
        post = Post.objects.filter(slug=slug, status='published').first()
        if post is None:
            return Response({"message": "Post not found."}, status=status.HTTP_404_NOT_FOUND)

        serializer = CommentSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        validated_data = serializer.validated_data        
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
            return None, Response({"message": "Comment not found."}, status=status.HTTP_404_NOT_FOUND) #there is 2 return statement, one is for comment and another is for response. If comment is None, it returns a response with a 404 status code and a message indicating that the comment was not found.
        # Check if the user is the author of the comment or an admin
        if comment.author != request.user and not request.user.is_staff:
            print("User is not the author or admin. Permission denied.")
            return None,Response(
                {"message": "You do not have permission to modify this comment."},
                status=status.HTTP_403_FORBIDDEN,
            )
        return comment, None

    @extend_schema(
        request=CommentSerializer,
        responses={200: CommentSerializer, 403: OpenApiResponse(description="Not allowed"),
                   404: OpenApiResponse(description="Comment not found")},
        tags=['Comments'],
    )
    def patch(self, request, pk):
        comment, error = self.get_comment(request, pk)
        if error:
            return error
        serializer = CommentSerializer(comment, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response({"message": "Comment updated successfully.", "comment": serializer.data})
    
    @extend_schema(
        request=None,
        responses={200: OpenApiResponse(description="Deleted successfully"),
                   403: OpenApiResponse(description="Not allowed"),
                   404: OpenApiResponse(description="Comment not found")},
        tags=['Comments'],
    )
    def delete(self, request, pk):
        comment, error = self.get_comment(request, pk)
        if error:
            return error
        if not comment:
            return Response({"message": "Comment not found."}, status=status.HTTP_404_NOT_FOUND)
        comment.delete()
        return Response({"message": "Comment deleted successfully."}, status=status.HTTP_200_OK)