# Atlas musculaire

App web pour apprendre la fonction des muscles en musculation : silhouette cliquable (face/dos), schémas animés où l'on voit les fibres se raccourcir, exercices, meilleure position d'étirement, idées reçues et sources vérifiées.

## Utilisation

Ouvrir `index.html` dans Safari ou Chrome. Tout tient dans ce seul fichier, et l'app fonctionne hors ligne (la police EB Garamond se charge en ligne si elle est disponible, sinon Iowan Old Style ou Georgia prend le relais).

Sur Mac : Safari → Fichier → Ajouter au Dock, pour l'utiliser comme une app.

## État

Atlas complet : les 16 groupes musculaires sont rédigés et animés, avec un catalogue de 73 exercices et un mode quiz à trois niveaux (repérage, fonctions, approfondi). Historique dans CHANGELOG.md.

## Version iPhone

`index.html` est la seule source. Après chaque modification, lancer `python3 build.py` : le script régénère `docs/` (page complète, manifeste, icônes, cache hors ligne), à servir avec GitHub Pages (Settings → Pages → branche `main`, dossier `/docs`). Ensuite, sur iPhone : ouvrir l'adresse dans Safari, puis Partager → Sur l'écran d'accueil.
