"""Décorateurs de vues."""

from functools import wraps
from time import perf_counter


def chronometrer(vue):
    """Ajoute à la réponse l'en-tête X-Duree-ms : la durée de la vue, en ms."""

    @wraps(vue)
    def enveloppe(request, *args, **kwargs):
        debut = perf_counter()
        reponse = vue(request, *args, **kwargs)
        reponse["X-Duree-ms"] = f"{(perf_counter() - debut) * 1000:.2f}"
        return reponse

    return enveloppe
