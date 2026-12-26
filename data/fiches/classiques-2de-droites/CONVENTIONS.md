# Conventions — grands classiques de « Équations de droites », Seconde (2)

Démarche et pièges : `docs/pratiques/fiches-exercices.md` (§ 2.3, § 4, § 5 : à lire).
Syntaxe ubumark : `docs/systeme/ubumark.md` (blocs `figure`, `courbe`) ; langage des figures : `docs/systeme/geometrie/dsl-builtins.md`.
Disposition et style à imiter : `data/fiches/classiques-2de-variations/` (md, sol, en, sol-en, generic.txt, verif/assert_all.py) ;
droites et repères : `data/fiches/classiques-1spe-geometrie-reperee/` ; pièces découpées : `data/fiches/classiques-2de-calcul-algebrique/`.
Les mathématiques sont fixées par `PLAN-EXERCICES.md` : rédiger, ne pas choisir un autre contenu.

## Programme (2de, `src/lib/server/programmes/transcriptions/2.md`, lignes 432 à 466)

**Dixième chapitre de l'année**, après nombres réels, multiples, calcul algébrique, équations, notion de fonction, variations, fonctions de
référence, tableaux de signes, vecteurs.

- Disponible : tout le collège (Pythagore, aires, vitesse moyenne, fonctions affines) ; en 2de : intervalles, identités remarquables,
  équations et inéquations du premier degré, exprimer y en fonction de x dans ax + by = c, fonction carré et sa courbe, x² = k, multiples et
  diviseurs, vecteurs, coordonnées, déterminant et colinéarité, distance ; **ce chapitre** : vecteur directeur, pente, équation cartésienne et réduite,
  tracer, parallèles ou sécantes, intersection de deux droites données par leur équation réduite, alignement.
- **Pas encore vu** : la résolution d'un système par combinaison ou substitution comme méthode nommée (passer par les deux équations
  réduites), vecteur normal, équation du second degré générale et discriminant, aire par le déterminant, PGCD, suites,
  tangente, liste en Python, symboles ∀ et ∃. Dire « pente » ou « coefficient directeur ».
- « Grands classiques » : rien d'autre que le disponible ; faisable seul, variantes autonomes comprises.
- « Pour aller plus loin » : l'outil neuf est **entièrement** expliqué dans l'énoncé, avec un exemple, avant de servir, **y compris
  dans la variante autonome**. Un énoncé ne renvoie jamais à un autre exercice.
- **Niveau de langue** : phrases courtes, un exemple numérique avant chaque cas général, au plus deux lettres neuves par question. Pas de jargon.

## Déjà en base, à ne pas refaire

« Les deux trains et la mouche » (2de), « Les cent volailles » (2de, équations en nombres entiers), « À égale distance d'un point et d'une droite » (1re spé),
« Archimède et l'aire sous la parabole » (Terminale), « Les lapins de Fibonacci » (1re spé : ne pas nommer la suite de Fibonacci comme un outil).

## Écriture

- Consignes à l'infinitif. Anglais britannique scolaire dans `en/` et `sol-en/` (gradient, y-intercept, equation of a line, direction vector,
  collinear points, parallel, intersect, half-plane, constraint, vertex/vertices, grid, lattice point expliqué, pheasant, rabbit). Monnaie : € dans les deux langues.
- Deux ou trois phrases d'histoire au plus ; aucun fait historique incertain, aucune citation.
- **Données fictives** : aucune marque, aucun nom de personne privée, gares nommées A, B, C, D, E. Tournures neutres, sans genre imposé à l'élève.
- `~…~` pour les calculs, `$…$` pour le reste (§ 4 de la démarche). Décimaux avec un POINT, dans les deux langues ; les intervalles
  entre `$` : `$[0\,;8]$`. Pas de crochets dans le texte brut. Pas de `\quad`, `\boxed`, `\phantom`, `\varphi`, `\varepsilon`, `\pmod` (font échouer le PDF).
  Dans un même exercice, une lettre n'a qu'un sens.
- Listes : `1.` puis `   a. …` à la ligne ; affichage 1) a) ; renvois « question 2) b) ». Jamais « 1. a. texte », jamais de paragraphe collé après une
  liste à puces (V388).
- Calcul de plus de ~35 caractères ou plus de 2 « = » : `align*` à une seule colonne d'alignement. Colonne étroite au PDF : couper les lignes longues.
- Tableaux : formules des cellules en `$…$` ; au plus 6 colonnes de valeurs.
- Figure : bloc natif ` ```figure ` ; courbe : bloc ` ```courbe `, `taille:` et `axes:` compris (4 couleurs au plus, noms de la palette), avec une
  `description:`. Repère orthonormé visuel pour toute figure de géométrie. Une figure d'énoncé ne donne aucune réponse. Pas d'image externe.
- Corrigé complet : commencer par une phrase qui dit l'idée, justifier chaque étape, conclure en français. Une lecture graphique se dit « on lit », un calcul se justifie.
- Version guidée : 6 questions au plus, sous-questions courtes. Si le plan est plus riche, garder tout mais en regroupant.

## Fichiers

`md/<CLÉ>-guided.md` pour tous ; `<CLÉ>-autonomous.md` si le plan l'indique (A) : même problème, 2 à 4 questions ouvertes,
corrigé propre. Mêmes noms dans `sol/`, `en/`, `sol-en/`. `plan.json` et `chapitre.json` sont déjà écrits : ne pas les
modifier. `generic.txt` : « CLÉ: f,g » ; déclarer une lettre annule la liste par défaut (f, g, h, u, v, w…) : les citer toutes. Fichier vide si aucune.

## Vérifications obligatoires (avant de rendre)

1. `verif/assert_all.py` : une assertion par résultat des corrigés (bibliothèque standard seulement, `Fraction` pour l'exact).
   `/Users/david/Coding/js/ubumaths/scripts/fiches/.venv/bin/python -I <fichier>`.
2. `pnpm check:ubumark <dossier>` : 0 problème.
3. `PYTHON_FICHES=/Users/david/Coding/js/ubumaths/scripts/fiches/.venv/bin/python pnpm fiche:verifier <dossier> "<titre>"`, et regarder les pages PNG, figures comprises.
4. Rendre la liste des **écarts au plan** et toute erreur trouvée dans le plan.
