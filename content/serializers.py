from rest_framework import serializers
from .models import Category, Post

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        
        fields = ['name', 'slug']
        read_only_fields = ['slug']  # Slug is read-only and will be generated automatically
    # def validate_name(self, value):
    #     if Category.objects.filter(name=value).exists():
    #         raise serializers.ValidationError("Category with this name already exists.")
    #     return value
    # def create(self, validated_data):
    #     # Automatically generate slug from name
    #     validated_data['slug'] = validated_data['name'].lower().replace(' ', '-')
    #     return super().create(validated_data)
    # def update(self, instance, validated_data):
    #     # Update the slug if the name is changed
    #     if 'name' in validated_data:
    #         validated_data['slug'] = validated_data['name'].lower().replace(' ', '-')
    #     return super().update(instance, validated_data)
    

class PostSerializer(serializers.ModelSerializer):
    # show category name instead of id
    category = CategorySerializer(read_only=True)
    # allow setting category by id when creating/updating a post
    category_id = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(),
        source='category',
        write_only=True,
        required=False,
        allow_null=True,
    )
    # show author name instead of id
    author = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Post
        fields = [
            'title', 'slug', 'author', 'category', 'category_id',
            'content', 'featured_image', 'status',
            'created_at', 'updated_at',
        ]
        read_only_fields = ['slug', 'author', 'created_at', 'updated_at']
        
        def validate_featured_image(self, value):
            if value.size > 5 * 1024 * 1024: 
                raise serializers.ValidationError("Image size must be under 5MB.")
            return value