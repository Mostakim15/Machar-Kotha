# comments/serializers.py
from rest_framework import serializers
from .models import Comment

from drf_spectacular.utils import extend_schema_field


class CommentSerializer(serializers.ModelSerializer):
    author = serializers.StringRelatedField(read_only=True)
    replies = serializers.SerializerMethodField()

    @extend_schema_field(serializers.ListField(child=serializers.DictField()))

    def get_replies(self, obj):
        return [
            {"id": r.id, "author": str(r.author), "body": r.body, "created_at": r.created_at}
            for r in obj.replies.all()
        ]

    class Meta:
        model = Comment
        fields = ['id', 'post', 'author', 'parent', 'body', 'replies', 'created_at', 'updated_at']
        read_only_fields = ['post', 'author', 'created_at', 'updated_at']

    def validate_parent(self, value):
        # Ensure that the parent comment is not a reply to another comment
        if value and value.parent is not None:
            raise serializers.ValidationError("Cannot reply to a reply.")
        return value