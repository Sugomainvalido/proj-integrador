from django.urls import path
from . import views

urlpatterns = [
  path('', views.home, name='home'),
  path('login/', views.loginUser, name='login'),
  path('logout/', views.logoutUser, name='logout'),
  path('convencional/', views.convencional, name='convencional'),
  path('enfermagem/', views.enfermagem, name='enfermagem'),
  path('presenca/<str:pk>/', views.presenca, name='presenca'),
  path('cadastro/', views.cadastro, name='cadastro')
]