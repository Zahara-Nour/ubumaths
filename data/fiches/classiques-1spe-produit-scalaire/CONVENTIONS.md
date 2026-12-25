# Conventions — grands classiques du « Produit scalaire », 1re spécialité (1_SPE)

Démarche et pièges : `docs/pratiques/fiches-exercices.md` (§ 2.3, § 3, § 4, § 5 : à lire).
Syntaxe ubumark : `docs/systeme/ubumark.md` ; langage des figures : `docs/systeme/geometrie/dsl-builtins.md`.
Disposition et style à imiter : `data/fiches/classiques-1spe-derivation/` et `data/fiches/classiques-1spe-suites/`
(md, sol, en, sol-en, generic.txt, verif/assert_all.py, verif/figures.py). Les mathématiques sont fixées par
`PLAN-EXERCICES.md` : rédiger, ne pas choisir un autre contenu.

## Programme (1re spé, `src/lib/server/programmes/transcriptions/1_SPE.md`, « Calcul vectoriel et produit scalaire »)

- Disponible : produit scalaire (projection orthogonale, formule avec le cosinus, coordonnées), symétrie, bilinéarité,
  orthogonalité, ‖u + v‖² et ‖u − v‖², formule d'Al-Kashi, MA·MB = 0 et cercle de diamètre [AB] ; vecteurs de 2de
  (Chasles, milieu, colinéarité) ; aire d'un triangle ½ ab sin Ĉ (2de : la rappeler) ; cosinus et sinus d'un angle, y
  compris obtus (chapitre de trigonométrie, avant celui-ci) : sin(180° − x) = sin x, cos² + sin² = 1 ; second degré ; Python.
- **Pas disponible** : théorème de l'angle inscrit, barycentre (sauf expliqué), produit scalaire dans l'espace (sauf
  expliqué), nombres complexes, formules d'addition. L'équation de cercle vient APRÈS (géométrie repérée) : « cercle de
  centre G et de rayon 2 » par MG = 2, sans équation.
- « Grands classiques » : rien d'autre que le disponible. Un élève de 1re doit pouvoir tout faire seul, variantes
  autonomes comprises.
- « Pour aller plus loin » : l'outil neuf est **entièrement** expliqué dans l'énoncé avant de servir (y compris dans la
  variante autonome), avec une question d'entraînement. Aucune connaissance de Terminale supposée. Un énoncé ne renvoie
  jamais à un autre exercice de la fiche.

## Déjà en base, à ne pas refaire

« Formule d'Al-Kashi », « Démontrer la formule d'Al-Kashi », « Formule de la médiane », « Deuxième formule de la Médiane »,
« Ensembles de points » (MA·MB = k), « Ensemble de points MA² − MB² = k », « Les hauteurs d'un triangle » et « Les hauteurs
d'un triangle sont concourantes », « Distance inaccessible » (un bateau vu de deux points : ne pas reprendre ce décor),
« Théorème de Viviani », « L'inégalité de Cauchy-Schwarz », « Parallélogramme et losange ». Réservés au chapitre
« géométrie repérée » : cercle d'Apollonius (MA = 2MB), cercle des neuf points, axe radical. Ne pas en parler.

## Écriture

- Consignes à l'infinitif. Anglais britannique scolaire dans `en/` et `sol-en/` (scalar product, cosine rule, sine rule,
  centroid, circumcentre, orthocentre).
- Deux ou trois phrases d'histoire ou de contexte au plus ; aucun fait historique incertain, aucune citation.
- `~…~` pour les calculs, `$…$` pour le reste (§ 4 de la démarche). Vecteurs et angles : `$\overrightarrow{AB}$`,
  `$\widehat{BAC}$`, `$\|\vec{u}\|$`. Décimaux avec un POINT, dans les deux langues. Pas de crochets dans le texte brut
  (segment : `$[AB]$`). Pas de `\quad`, `\boxed`, `\phantom`, `\varphi`. Dans un même exercice, une lettre n'a qu'un sens.
- Listes : `1.` puis `   a. …` à la ligne ; affichage 1) a) ; renvois « question 2) b) ».
- Calcul de plus de ~35 caractères ou plus de 2 « = » : `align*`. Colonne étroite au PDF : couper les lignes longues.
- Python : bloc ` ```python ` ; dans le texte, identifiants entre backticks. Tout programme est exécuté dans `assert_all.py`.
- Figure : bloc natif ` ```figure ` (4 couleurs au plus, noms de la palette), unités égales. Une figure d'énoncé ne donne
  aucune réponse. Pas d'image externe. Chaque nom de point lisible, hors des traits.
- Corrigé complet : chaque étape justifiée, conclusion en français. Commencer par une phrase qui dit l'idée. Garder les
  valeurs exactes dans les calculs, n'arrondir qu'à la fin.

## Fichiers

`md/<CLÉ>-guided.md` pour tous ; `<CLÉ>-autonomous.md` seulement si le plan l'indique (A) : même problème, 2 à 4
questions ouvertes, corrigé propre. Mêmes noms dans `sol/`, `en/`, `sol-en/`. `plan.json` et `chapitre.json` sont déjà
écrits : ne pas les modifier.

## Vérifications obligatoires (avant de rendre)

1. `verif/assert_all.py` : une assertion par résultat des corrigés (sympy, Fraction), programmes exécutés compris.
   `scripts/fiches/.venv/bin/python -I <fichier>` (sympy et pymupdf y sont).
2. `pnpm check:ubumark <dossier>` : 0 problème.
3. Rendre la liste des **écarts au plan** et toute erreur trouvée dans le plan.
