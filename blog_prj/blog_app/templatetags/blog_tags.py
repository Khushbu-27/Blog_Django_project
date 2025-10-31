
from django import template
from blog_app.models import BlogPost

register = template.Library()

@register.inclusion_tag('recent_posts.html')
def recent_posts():
    posts = BlogPost.objects.order_by('-created_at')[:5]
    return {'recent_posts': posts}
