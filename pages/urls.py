from django.urls import path
from . import views

urlpatterns = [
    path('', views.HomeView.as_view(), name='home'),
    path('about/', views.AboutView.as_view(), name='about'),
    path('pages/', views.PostListView.as_view(), name='pages_list'),
    
    # Rutas del CRUD
    path('pages/<int:pk>/', views.PostDetailView.as_view(), name='post_detail'),
    path('pages/create/', views.PostCreateView.as_view(), name='post_create'),
    path('pages/<int:pk>/update/', views.PostUpdateView.as_view(), name='post_update'),
    path('pages/<int:pk>/delete/', views.PostDeleteView.as_view(), name='post_delete'),
]