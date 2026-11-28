# from django.db import models
# from django.contrib.auth.models import User
# from django.utils import timezone

# # 1. Category Table
# class Category(models.Model):
#     name = models.CharField(max_length=100, unique=True)
#     slug = models.SlugField(max_length=100, unique=True)
#     created_at = models.DateTimeField(auto_now_add=True)

#     # def __init__(self, *args, **kwargs):
#     #     super().__init__(*args, **kwargs)

#     def __str__(self):
#         return self.name

# # 2. Tag Table
# class Tag(models.Model):
#     name = models.CharField(max_length=50, unique=True)
#     slug = models.SlugField(max_length=50, unique=True)

#     def __str__(self):
#         return self.name

# # 3. Post/Article Table
# class Post(models.Model):
#     STATUS_CHOICES = (
#         ('draft', 'Draft'),
#         ('scheduled', 'Scheduled'),
#         ('published', 'Published'),
#     )

#     title = models.CharField(max_length=200)
#     slug = models.SlugField(max_length=200, unique=True)
#     author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='blog_posts')
#     category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name='posts')
#     tags = models.ManyToManyField(Tag, blank=True, related_name='posts')
#     content = models.TextField() # Rich text content for the post
#     featured_image = models.ImageField(upload_to='blog_banners/', blank=True, null=True)
#     status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='draft')
#     published_at = models.DateTimeField(default=timezone.now)
#     created_at = models.DateTimeField(auto_now_add=True)
#     updated_at = models.DateTimeField(auto_now=True)

#     def __str__(self):
#         return self.title

# # 4. Comment Table
# class Comment(models.Model):
#     post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments')
#     user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='comments')
#     parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True, related_name='replies') # For Multi-level comment
#     content = models.TextField()
#     created_at = models.DateTimeField(auto_now_add=True)

#     def __str__(self):
#         return f"Comment by {self.user.username} on {self.post.title}"




