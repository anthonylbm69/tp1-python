# TP 1 · Réponses

## Question 1

`config` est le projet : il contient la configuration du site entier (réglages, routes principales, points d'entrée WSGI/ASGI). `reservations` est une application : un module qui s'occupe d'un seul sujet, avec ses vues, ses routes et ses templates. Un projet assemble plusieurs applications, et une application peut être réutilisée dans un autre projet.

## Question 2

`/etat/` fonctionne encore : la vue est importée comme n'importe quel code Python par `config/urls.py`, et elle n'utilise pas de template. En revanche, `/` donne une erreur 500 `TemplateDoesNotExist` : Django ne cherche les dossiers `templates/` que dans les applications de `INSTALLED_APPS` (`APP_DIRS = True`).

## Question 3

Le code appelant ne peut pas oublier le cas d'erreur sans s'en apercevoir. Avec `None`, l'oubli provoquerait plus loin un `AttributeError` peu clair. L'exception a un nom précis, contient la référence, et chaque appelant décide quoi en faire : une page 404 pour le site, du JSON pour l'API.

## Question 4

Les paramètres placés après l'étoile doivent être passés par leur nom : `filtrer(categorie="salles")`. `filtrer("salles")` lève un `TypeError`. L'appel est plus lisible, et on ne peut pas confondre les deux critères, qui sont tous deux des chaînes.

## Question 5

L'adresse n'est écrite qu'à un seul endroit, dans `urls.py`. Si elle change, tous les liens suivent. De plus, un nom de route faux ou une référence mal formée provoque une erreur `NoReverseMatch` tout de suite, au lieu d'un lien cassé que personne ne remarque.

## Question 6

Le chemin identifie une ressource précise : sans la référence, il n'y a pas de fiche. La chaîne de requête modifie l'affichage d'une ressource, avec des paramètres facultatifs : recherche, tri, pagination. `/` reste le catalogue, avec ou sans `?q=`. C'est aussi ce qu'envoie un formulaire HTML en GET.

## Question 7

`catalogue.py` est du Python pur : il ne connaît ni Django ni HTTP. On peut donc le tester sans requête et l'utiliser ailleurs, dans un script par exemple. C'est à la vue de traduire l'erreur métier en réponse HTTP : `Http404` dans le site, JSON dans l'API.

## Question 8

- `/materiels/ord-0001/` : c'est le routeur. Le convertisseur refuse les minuscules, donc aucune route ne correspond (`Resolver404`), et la vue n'est jamais appelée.
- `/materiels/ZZZ-9999/` : c'est la vue `fiche`. Le format est bon, la route correspond, mais `chercher` lève `MaterielIntrouvable`, que la vue transforme en `Http404`.

## Question 9

`/etat/` n'est plus atteinte : Django teste les routes dans l'ordre et s'arrête à la première qui correspond. `etat` est un slug valide, donc c'est la vue de `<slug:page>/` qui répond, avec `page="etat"`. Il faut placer les routes générales après les routes précises.

## Question 10

Le client de l'API est un programme : il attend du JSON et ne saurait pas lire une page HTML. Le statut 404 lui signale l'erreur, et le corps JSON lui en donne la raison dans un format qu'il sait traiter.
