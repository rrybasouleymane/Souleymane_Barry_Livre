from django.urls import path
from .views import liste_livres, ajouter_livre

urlpatterns = [
    path('', liste_livres, name='liste_livres'),
    path('ajouter/', ajouter_livre, name='ajouter_livre'),
]
