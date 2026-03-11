from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, nome='home'),
    path('sobre/', views.sobre, nome='sobre'),
    path('projetos/', views.projetos, nome='projetos'),
    path('contatos/', views.contatos, nome='contatos '),
]