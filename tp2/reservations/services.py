"""Règles métier de la réservation."""

import logging

from django.db import transaction

from .catalogue import MaterielIntrouvable
from .models import Materiel, Reservation

logger = logging.getLogger(__name__)


class MaterielIndisponible(Exception):
    """Le matériel est hors service ou déjà réservé sur la période."""


def reserver(*, reference, emprunteur, debut, fin, motif):
    """Crée une demande de réservation et la renvoie."""
    with transaction.atomic():
        try:
            # Verrou sur la ligne du matériel jusqu'à la fin de la transaction
            materiel = Materiel.objects.select_for_update().get(reference=reference)
        except Materiel.DoesNotExist as erreur:
            raise MaterielIntrouvable(reference) from erreur

        if materiel.etat != Materiel.Etat.EN_SERVICE:
            logger.warning(
                "Refus : %s est %s", reference, materiel.get_etat_display().lower()
            )
            raise MaterielIndisponible(f"{reference} n'est pas en service")

        if materiel.reservations.actives().chevauchant(debut, fin).exists():
            logger.warning("Refus : %s déjà réservé du %s au %s", reference, debut, fin)
            raise MaterielIndisponible(f"{reference} est déjà réservé sur la période")

        reservation = Reservation.objects.create(
            materiel=materiel, emprunteur=emprunteur, debut=debut, fin=fin, motif=motif
        )
    logger.info(
        "Réservation %s : %s du %s au %s (utilisateur %s)",
        reservation.pk,
        reference,
        debut,
        fin,
        emprunteur.pk,
    )
    return reservation
