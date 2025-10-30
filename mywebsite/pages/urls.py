from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),         # Named route for homepage
    path('about/', views.about, name='about'), # Named route for about page
]
