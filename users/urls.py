from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.UserCreateView.as_view(), name='user-register'),
    path('me/', views.UserDetailView.as_view(), name='user-detail'),
    # Убрали JWT endpoints
]