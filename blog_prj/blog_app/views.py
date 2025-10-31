from django.shortcuts import render, redirect, get_object_or_404
from .models import BlogPost, BlogCategory


def get_blog_posts(request):

    blog_posts = BlogPost.objects.all().order_by('-created_at')
    categories = BlogCategory.objects.all()
    recent_posted = BlogPost.objects.all().order_by('-created_at')[:5]

    context = {
        'blog_posts': blog_posts,
        'categories': categories,
        'recent_posts': recent_posted,
    }

    return render(request, 'blog_posts.html', context)

def get_blog_details(request, blog_post_id):

    blog_post = get_object_or_404(BlogPost, id=blog_post_id)
    recent_posted = BlogPost.objects.all().order_by('-created_at')[:5]

    context = {
        'blog_post': blog_post,
        'recent_posts': recent_posted,
    }

    return render(request, 'blog_details.html', context)

def add_blog(request):

    categories = BlogCategory.objects.all()
    recent_posted = BlogPost.objects.all().order_by('-created_at')[:5]

    if request.method == 'POST':
        title = request.POST.get('title')
        content = request.POST.get('content')
        author = request.POST.get('author')
        category_id = request.POST.get('category')
        category = BlogCategory.objects.get(id=category_id)
        BlogPost.objects.create(
            title=title,
            content=content,
            author=author,
            category=category
        )
        return redirect('post_list')

    context = {
        'categories': categories,
        'recent_posts': recent_posted,
    }

    return render(request, 'add_blog.html', context)

def recent_posts(request):

    posts = BlogPost.objects.all().order_by('-created_at')[:5]
    return render(request, 'recent_posts.html', {
        'recent_posts': posts,
    })

def get_posts_by_category(request, blog_category_id):

    category = get_object_or_404(BlogCategory, id=blog_category_id)
    posts = BlogPost.objects.filter(category=category).order_by('-created_at')
    categories = BlogCategory.objects.all()

    context = {
        'blog_posts': posts,
        'categories': categories,
        'selected_category': category
    }

    return render(request, 'blog_posts.html', context)
