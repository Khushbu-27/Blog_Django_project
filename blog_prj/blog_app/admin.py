from django.contrib import admin

from blog_app.models import BlogPost, BlogCategory


admin.site.register(BlogPost)
admin.site.register(BlogCategory)