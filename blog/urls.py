from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='blog-home'),
    path('post/<str:post_id>/info/', views.post_info, name='post-info'),
]
