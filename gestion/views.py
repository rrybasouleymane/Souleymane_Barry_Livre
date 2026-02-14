from django.shortcuts import render

# Create your views here.

from django.shortcuts import render, redirect
from django.core.paginator import Paginator
from django.db.models import Count
from .models import Livre, Emprunt


from django.shortcuts import render
from django.core.paginator import Paginator
from django.db.models import Count
from .models import Livre

def liste_livres(request):
    # 1Tous les livres (sans filtre)
    livres_list = Livre.objects.all().order_by('id')

    # 2 Pagination (5 livres par page)
    paginator = Paginator(livres_list, 5)

    # 3Numéro de page (?page=2)
    page_number = request.GET.get('page')

    # 4️⃣ Page paginée envoyée au template
    livres = paginator.get_page(page_number)

    # 5️⃣ Statistiques
    total_disponibles = Livre.objects.filter(disponible=True).count()

    auteur_plus = Livre.objects.values('auteur').annotate(
        total=Count('id')
    ).order_by('-total').first()

    # 6️⃣ Rendu
    return render(request, 'livres/liste.html', {
        'livres': livres,
        'total_disponibles': total_disponibles,
        'auteur_plus': auteur_plus
    })


#  Ajouter un livre
def ajouter_livre(request):
    if request.method == 'POST':
        Livre.objects.create(
            titre=request.POST['titre'],
            auteur=request.POST['auteur'],
            isbn=request.POST['isbn']
        )
        return redirect('liste_livres')
    return render(request, 'livres/ajouter.html')

