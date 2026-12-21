"""Vues HTML du site."""

from django.http import Http404, HttpResponse
from django.shortcuts import render

from .catalogue import MaterielIntrouvable, chercher, compter_par_categorie, filtrer
from .decorateurs import chronometrer


def etat(request):
    """Page de supervision : le site répond."""
    return HttpResponse("OK", content_type="text/plain")


@chronometrer
def catalogue(request):
    """Tout le catalogue, ou le résultat de la recherche ?q=."""
    q = request.GET.get("q", "")
    contexte = {
        "titre": "Catalogue",
        "materiels": filtrer(texte=q),
        "categories": compter_par_categorie(),
        "q": q,
    }
    return render(request, "reservations/catalogue.html", contexte)


def par_categorie(request, nom):
    """Les matériels d'une catégorie."""
    categories = compter_par_categorie()
    if nom not in categories:
        raise Http404(f"Catégorie inconnue : {nom}")
    contexte = {
        "titre": nom.capitalize(),
        "materiels": filtrer(categorie=nom),
        "categories": categories,
    }
    return render(request, "reservations/catalogue.html", contexte)


def fiche(request, reference):
    """La fiche d'un matériel."""
    try:
        materiel = chercher(reference)
    except MaterielIntrouvable as erreur:
        raise Http404(f"Matériel inconnu : {reference}") from erreur
    return render(request, "reservations/materiel.html", {"materiel": materiel})


def page_introuvable(request, exception):
    """Page 404 du site, branchée par handler404 dans config/urls.py."""
    return render(request, "reservations/404.html", status=404)
