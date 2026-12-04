# comments/serializers.py
from rest_framework import serializers
from .models import Comment


class CommentSerializer(serializers.ModelSerializer):
    author = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Comment
        fields = ['id', 'post', 'author', 'parent', 'body', 'created_at', 'updated_at']
        read_only_fields = ['post', 'author', 'created_at', 'updated_at']

    def validate_parent(self, value):
        # Ensure that the parent comment is not a reply to another comment
        if value and value.parent is not None:
            raise serializers.ValidationError("Cannot reply to a reply.")
        return value