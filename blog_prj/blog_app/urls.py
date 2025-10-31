from django.urls import path
from . import views

urlpatterns = [
    path('', views.get_blog_posts, name='post_list'),
    path('post/<int:blog_post_id>/', views.get_blog_details, name='post_detail'),
    path('add-blog/', views.add_blog, name='add_blog'),
    path('recent-posts/', views.recent_posts, name='recent_posts'),
    path('category/<int:blog_category_id>/', views.get_posts_by_category, name='posts_by_category'),

]
