from rest_framework import serializers
from .models import Category, Post

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        
        fields = ['name', 'slug']
        read_only_fields = ['slug']  # Slug is read-only and will be generated automatically
    def validate_name(self, value):
        if Category.objects.filter(name=value).exists():
            raise serializers.ValidationError("Category with this name already exists.")
        return value
    def create(self, validated_data):
        # Automatically generate slug from name
        validated_data['slug'] = validated_data['name'].lower().replace(' ', '-')
        return super().create(validated_data)
    def update(self, instance, validated_data):
        # Update the slug if the name is changed
        if 'name' in validated_data:
            validated_data['slug'] = validated_data['name'].lower().replace(' ', '-')
        return super().update(instance, validated_data)
    

class PostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = ['id', 'title', 'slug', 'author', 'category', 'content', 'featured_image', 'status', 'created_at', 'updated_at']