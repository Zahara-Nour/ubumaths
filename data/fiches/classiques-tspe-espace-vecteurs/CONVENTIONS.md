# Conventions — grands classiques de « Vecteurs de l'espace », Terminale spécialité (T_SPE)

Démarche et pièges : `docs/pratiques/fiches-exercices.md` (§ 2.3, § 3, § 4, § 5 : à lire).
Syntaxe ubumark : `docs/systeme/ubumark.md` ; langage des figures : `docs/systeme/geometrie/dsl-builtins.md`. Disposition et style à imiter :
`data/fiches/classiques-1spe-geometrie-reperee/` et `data/fiches/classiques-tspe-integration/` (md, sol, en, sol-en, generic.txt, verif/assert_all.py,
verif/figures.py). Figure de cube en perspective : `data/fiches/classiques-1spe-produit-scalaire/plus-loin/md/P01-guided.md`. Les mathématiques sont fixées par `PLAN-EXERCICES.md` :
rédiger, ne pas choisir un autre contenu.

## Programme (Tle spé, `src/lib/server/programmes/transcriptions/T_SPE.md`, lignes 217 à 246)

Premier des trois chapitres de géométrie dans l'espace. Il vient après l'analyse et le dénombrement.

- Disponible : tout le programme de 1re spé ; vecteurs de l'espace, translations, combinaisons linéaires, colinéarité, droites et vecteurs directeurs, plans (un point et deux vecteurs non colinéaires), direction d'un plan, vecteurs
  coplanaires, bases et repères, décomposition d'un vecteur, coordonnées ; positions relatives de droites et de plans ; géométrie du collège et de 2de (Pythagore, Thalès, centre de gravité d'un triangle, volumes).
- **Pas disponible** (chapitres suivants) : produit scalaire dans l'espace, orthogonalité d'une droite et d'un plan, vecteur normal, équation de plan, représentation paramétrique, formule de la distance par les coordonnées. Les longueurs se calculent par Pythagore dans un triangle ou un carré.
- Le barycentre pondéré est un approfondissement : ne pas employer le mot ; dire « centre de gravité ».
- « Grands classiques » : un élève de Terminale doit pouvoir tout faire seul, variantes autonomes comprises.
- « Pour aller plus loin » : l'outil neuf est **entièrement** expliqué dans l'énoncé avant de servir (y compris dans une variante autonome). Aucune connaissance du supérieur supposée. Un énoncé ne renvoie jamais à un autre exercice.

## Déjà en base, à ne pas refaire

« Le barycentre » (1re, dans le plan), « Le centre de gravité d'un triangle », « L'angle du méthane » (tétraèdre dans un cube, produit scalaire), sujets de bac sur le cube (sections calculées par une équation de plan), Varignon dans le plan (2de).
Réservés aux chapitres suivants : l'octaèdre caché dans le cube, la sphère circonscrite, les hauteurs d'un tétraèdre, la perspective centrale : n'en parler nulle part.

## Écriture

- Consignes à l'infinitif. Anglais britannique scolaire dans `en/` et `sol-en/` (tetrahedron, centroid, median, midpoint, coplanar, collinear, linear combination, direction of a plane, cross-section, skew, parallelogram, trapezium, cuboid).
- Deux ou trois phrases de contexte au plus ; aucun fait historique incertain, aucune citation. Seuls faits admis : ceux du plan.
- Vecteurs : `$\overrightarrow{AB}$`, `$\vec{u}$`, vecteur nul `$\vec{0}$`. Dans un énoncé, distinguer toujours le vecteur `$\overrightarrow{AB}$` et la longueur `$AB$`. Les égalités du plan notées sans flèche sont vectorielles : mettre les flèches.
  Coordonnées dans le texte : `$\overrightarrow{IJ}\left(-\dfrac{1}{2}\,;\dfrac{1}{2}\,;0\right)$` ; points : `$I\left(1\,;\dfrac{1}{2}\,;0\right)$`. Accents des points : `$A'$` en LaTeX, jamais en `~…~`.
- `~…~` pour les calculs de nombres, `$…$` pour le reste (§ 4 de la démarche). Décimaux avec un POINT, dans les deux langues. Pas de crochets dans le texte brut (segment : `$[AB]$`).
  Pas de `\quad`, `\boxed`, `\phantom`, `\varphi`, `\varepsilon`, `\lfloor` (ils cassent ou abîment le PDF). Un produit de deux termes indicés s'écrit avec `\times` ; un coefficient binomial suivi d'une lettre aussi. Dans un même exercice, une lettre n'a qu'un sens.
- Listes : `1.` puis `   a. …` à la ligne ; affichage 1) a) ; renvois « question 2) b) ». Jamais de paragraphe collé après une liste à puces.
- Calcul de plus de ~35 caractères ou plus de 2 « = » : `align*` à une seule colonne d'alignement. Colonne étroite au PDF : couper les lignes longues (les flèches élargissent).
- Figure : bloc natif ` ```figure ` (4 couleurs au plus, noms de la palette), avec une ligne `description:`. Perspective cavalière ; arêtes cachées en tirets (vérifier lesquelles le sont) ; étiquettes placées pour ne toucher aucun trait. Une figure
  d'énoncé ne donne aucune réponse. Pas d'image externe. Coordonnées **calculées** par une projection dans `verif/figures.py`, contrôlées dans `assert_all.py`.
- Corrigé complet : chaque étape justifiée, propriété nommée, conclusion en français. Commencer par une phrase qui dit l'idée. N'arrondir qu'à la fin ; distinguer `=` et `\approx`.
- Version guidée : 6 questions au plus. Si le plan est plus riche, garder tout mais en regroupant.

## Fichiers

`md/<CLÉ>-guided.md` pour tous ; `<CLÉ>-autonomous.md` si le plan l'indique (A) : même problème, 2 à 4 questions ouvertes, corrigé propre. Mêmes noms dans `sol/`, `en/`, `sol-en/`. `plan.json` et `chapitre.json` sont déjà
écrits : ne pas les modifier. `generic.txt` : « CLÉ: f,g » ; déclarer une lettre annule la liste par défaut (f, g, h, u, v, w…) : les citer toutes ; fichier vide si aucune.

## Vérifications obligatoires (avant de rendre)

1. `verif/assert_all.py` : une assertion par résultat des corrigés (`Fraction`, `math` ; pas de sympy dans ce venv).
   `/Users/david/Coding/js/ubumaths/scripts/fiches/.venv/bin/python -I <fichier>`.
2. `pnpm check:ubumark <dossier>` : 0 problème.
3. `PYTHON_FICHES=/Users/david/Coding/js/ubumaths/scripts/fiches/.venv/bin/python pnpm fiche:verifier <dossier> "<titre>"`, et relire les pages PNG, figures comprises.
4. Rendre la liste des **écarts au plan** et toute erreur trouvée dans le plan.
