"""Vues JSON de l'API."""

from dataclasses import asdict

from django.http import JsonResponse

from .catalogue import MaterielIntrouvable, chercher, filtrer


def liste(request):
    """Tout le catalogue."""
    return JsonResponse({"materiels": [asdict(materiel) for materiel in filtrer()]})


def detail(request, reference):
    """Un matériel, ou une erreur 404 en JSON."""
    try:
        materiel = chercher(reference)
    except MaterielIntrouvable:
        return JsonResponse({"erreur": "Matériel inconnu"}, status=404)
    return JsonResponse(asdict(materiel))
