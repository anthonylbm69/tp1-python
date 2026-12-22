# TP 2 · Réponses

Binôme :

## Question 1

- Sans `makemigrations`, Django ne voit pas le changement : aucune migration ne le décrit, donc la base garde l'ancienne structure. Le code utilise alors des colonnes qui n'existent pas, ce qui provoque une erreur `OperationalError: no such column`. `runserver` signale seulement les migrations non appliquées, pas les changements de modèles oubliés.
- Si l'on fait `makemigrations` mais pas `migrate`, le fichier de migration existe, mais la base n'a pas changé. On obtient la même erreur SQL, et `runserver` affiche « You have N unapplied migration(s) ».

## Question 2

Avec `CASCADE`, supprimer une catégorie supprimerait tous ses matériels, puis leurs réservations, car `Reservation.materiel` est en `PROTECT`. Ici, ce `PROTECT` bloquerait donc toute la suppression dès qu'un matériel a une réservation. Sans réservation, tout le matériel de la catégorie disparaîtrait d'un seul clic dans l'administration. `PROTECT` oblige à déplacer ou à supprimer le matériel volontairement d'abord.

## Question 3

Aucune vue HTML n'a changé. Seules les deux vues de l'API ont dû passer de `asdict` à `en_dict()`. Les vues n'appellent que `chercher`, `filtrer` et `compter_par_categorie`, qui ont gardé leur nom, leurs paramètres et leur exception. Le stockage, liste ou base, est caché derrière ces fonctions. C'est l'intérêt de la séparation faite au TP 1. Il a fallu adapter un template, `materiel.html`, parce que `categorie` est devenue un objet et `en_service` un champ `etat`.

## Question 4

Sans `select_related`, l'API exécute 10 requêtes pour 9 matériels : une requête pour la liste, puis une par matériel. En effet, `en_dict()` lit `self.categorie.slug`, et chaque accès à `categorie` charge la catégorie à la demande. C'est le problème « N+1 » : 1 + N requêtes. Avec `select_related("categorie")`, Django fait une jointure SQL et ramène tout en une seule requête. Mesuré sur la base de départ à 8 matériels : 9 requêtes sans, 1 avec.

## Question 5

Au moment où l'on a besoin des résultats, pas quand on appelle `filtrer()` : un QuerySet est paresseux. `filtrer()` ne fait que construire la requête. Elle part quand la vue ou le template parcourt le QuerySet (`for`, `{% for %}`), ou quand on appelle `list()`, `len()`, `count()`, `exists()` ou `bool()`. Après le premier parcours, le résultat est gardé en cache.

## Question 6

La vue n'est pas le seul chemin vers la base : il y a aussi l'administration, le shell, les commandes, les fixtures, les scripts, et le code de demain. La base est le dernier rempart : elle refuse la donnée incohérente quel que soit le chemin, même si quelqu'un oublie la vérification. Une vérification dans la vue reste utile pour afficher un message clair à l'utilisateur, mais elle ne garantit rien seule.

## Question 7

Une `CheckConstraint` ne regarde qu'une ligne à la fois : elle peut comparer `debut` et `fin` d'une même réservation, mais pas une réservation avec les autres. Pour détecter un chevauchement, il faut comparer la nouvelle ligne avec les lignes existantes du même matériel. Cela demande une requête, et c'est le rôle du service. PostgreSQL propose bien une contrainte d'exclusion (`ExclusionConstraint`), mais SQLite non.

## Question 8

Non. L'administration est faite pour l'équipe qui gère le parc : ajouter du matériel, corriger une fiche, valider des demandes. Elle est réservée aux comptes `is_staff`, donne accès direct aux données et suit la structure des tables, pas le parcours d'un étudiant. Les étudiants ont besoin d'un site à eux : chercher, réserver, voir leurs demandes, avec seulement les droits nécessaires.

## Question 9

Un refus n'est pas une panne : l'application a fait exactement ce qu'elle devait faire, refuser une demande impossible. `ERROR` signale un problème du système qui demande une intervention, par exemple une exception imprévue ou une base inaccessible. Si chaque refus était une `ERROR`, les vraies erreurs seraient noyées et les alertes sonneraient pour rien. `WARNING` dit « situation à surveiller » : si les refus se multiplient, on le verra.

## Question 10

Les deux requêtes vérifient en même temps qu'il n'y a pas de réservation sur la période. Les deux voient « libre », puis les deux créent leur réservation, et la caméra est réservée deux fois. C'est une situation de compétition (*race condition*). Avec `select_for_update()` dans une transaction, la seconde attend que la première ait fini : elle voit alors la réservation créée et est refusée.

## Question 11

- Les mots de passe, et tout secret : jetons, clés d'API, cookies de session, `SECRET_KEY`.
- Les données personnelles sensibles : numéro de carte bancaire, données de santé, et en général tout ce que le RGPD protège sans nécessité. C'est pourquoi le journal de Campus écrit l'identifiant de l'utilisateur et pas son nom ou son e-mail.
