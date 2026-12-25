# Conventions — grands classiques de « Mesurer l'espace : le produit scalaire », Terminale spécialité (T_SPE)

Démarche et pièges : `docs/pratiques/fiches-exercices.md` (§ 2.3, § 3, § 4, § 5 : à lire).
Syntaxe ubumark : `docs/systeme/ubumark.md` (bloc ` ```solide ` vers la ligne 2949, réglages dans `src/lib/block-catalog/solide.ts`) ; langage des
figures planes ` ```figure ` : `docs/systeme/geometrie/dsl-builtins.md`. Disposition et style à imiter : `data/fiches/classiques-tspe-integration/`
(md, sol, en, sol-en, generic.txt, verif/assert_all.py, verif/figures.py) ; géométrie : `data/fiches/classiques-1spe-produit-scalaire/`. Les
mathématiques sont fixées par `PLAN-EXERCICES.md` : rédiger, ne pas choisir un autre contenu.

## Programme (Tle spé, `src/lib/server/programmes/transcriptions/T_SPE.md`, « Orthogonalité et distances dans l'espace », lignes 247 à 279)

Le chapitre suit « Se repérer et se déplacer dans l'espace : les vecteurs » et **précède** « représenter les objets de l'espace par des équations ».

- Disponible : tout le programme de 1re spé (produit scalaire dans le plan, Al-Kashi, trigonométrie) ; vecteurs, droites, plans, bases et repères de l'espace,
  positions relatives ; produit scalaire dans l'espace, bilinéarité, norme, polarisation, repère orthonormé, distance ; orthogonalité de droites et de plans,
  vecteur normal, plan passant par un point et de vecteur normal donné, projeté orthogonal sur une droite et sur un plan, distance à une droite ou à un plan, plan médiateur.
- **Pas disponible** : équation cartésienne d'un plan, représentation paramétrique d'une droite, équation d'une sphère (chapitre suivant), produit vectoriel, produit mixte,
  déterminant, barycentre (le définir par une somme de vecteurs s'il sert), matrices, coordonnées sphériques (les expliquer). Un point est sur une droite : par la colinéarité ; dans un plan de vecteur
  normal n passant par A : par `AM · n = 0`.
- « Grands classiques » : un élève de Terminale doit pouvoir tout faire seul, variantes autonomes comprises.
- « Pour aller plus loin » : l'outil neuf est **entièrement** expliqué dans l'énoncé avant de servir (y compris dans une
  variante autonome). Aucune connaissance du supérieur supposée. Un énoncé ne renvoie jamais à un autre exercice.

## Déjà en base, à ne pas refaire

« L'angle du méthane » (centre d'un tétraèdre régulier : ne pas parler de molécule), « Le plan médiateur et la sphère », « Trois plans médiateurs et le centre d'une
sphère », « Le point équidistant de quatre points de l'espace », « Un tétraèdre dont les sommets sont sur une sphère » (bac, avec équations de plans), « Deux hauteurs d'un
tétraèdre qui se coupent » (bac, avec équations), « Un théorème de Pythagore pour un tétraèdre », « Le symétrique d'un point et le plus court chemin » (plan).
Un autre lot écrit les médianes d'un tétraèdre, Varignon dans l'espace, la section hexagonale du cube et la diagonale du cube percée au tiers : ne pas les traiter.

## Écriture

- Consignes à l'infinitif. Anglais britannique scolaire dans `en/` et `sol-en/` (scalar product, normal vector, orthogonal projection, perpendicular bisector plane, altitude, skew lines,
  latitude, longitude, great circle, circumscribed sphere, face, edge, vertex, vertices, dihedral angle → « angle between two faces »).
- Deux ou trois phrases d'histoire ou de contexte au plus ; aucun fait historique incertain, aucune citation. Seuls faits admis : ceux du plan.
- `~…~` pour les calculs, `$…$` pour le reste (§ 4 de la démarche). Vecteurs : `$\overrightarrow{AB}$`, `$\vec{u}\begin{pmatrix}a\\b\\c\end{pmatrix}$` ; produit scalaire `\cdot` ; norme `\|\vec{u}\|` ;
  points `$A(2\,;1\,;0)$`. Décimaux avec un POINT, dans les deux langues. Pas de crochets dans le texte brut (segment : `$[AB]$`). Pas de `\quad`, `\boxed`, `\phantom`, `\varphi`, `\varepsilon`
  (ils cassent ou abîment le PDF) : latitude et longitude s'appellent `L` et `\ell` ou des lettres simples ; le nombre d'or s'écrit `\phi`. Dans un même exercice, une lettre n'a qu'un sens.
- Ne pas confondre droites **orthogonales** et **perpendiculaires** (sécantes). Dire sur quels deux vecteurs non colinéaires d'un plan on teste une orthogonalité à ce plan.
- Listes : `1.` puis `   a. …` à la ligne ; affichage 1) a) ; renvois « question 2) b) ». Jamais de paragraphe collé après une liste à puces.
- Calcul de plus de ~35 caractères ou plus de 2 « = » : `align*` à une seule colonne d'alignement. Colonne étroite au PDF : couper les lignes longues.
- Figure : bloc natif ` ```solide ` (cube, pavé, repère) ou ` ```figure ` (projection plane calculée), 4 couleurs au plus, noms de la palette, seulement si le plan le dit, avec une ligne
  `description:` dans ` ```figure `. Arêtes cachées en tirets. Une figure d'énoncé ne donne aucune réponse. Pas d'image externe. Coordonnées calculées dans `verif/figures.py`.
- Corrigé complet : chaque étape justifiée, théorème nommé avec ses hypothèses vérifiées, conclusion en français. Commencer
  par une phrase qui dit l'idée. N'arrondir qu'à la fin ; distinguer `=` et `\approx`.
- Version guidée : 6 questions au plus. Si le plan est plus riche, garder tout mais en regroupant.

## Fichiers

`md/<CLÉ>-guided.md` pour tous ; `<CLÉ>-autonomous.md` seulement si le plan l'indique (A) : même problème, 2 à 4
questions ouvertes, corrigé propre. Mêmes noms dans `sol/`, `en/`, `sol-en/`. `plan.json` et `chapitre.json` sont déjà
écrits : ne pas les modifier. `generic.txt` : « CLÉ: f,g » ; déclarer une lettre annule la liste par défaut (f, g, h, u, v, w…) : les citer toutes.

## Vérifications obligatoires (avant de rendre)

1. `verif/assert_all.py` : une assertion par résultat des corrigés (`Fraction`, `math` ; pas de sympy dans ce venv).
   `/Users/david/Coding/js/ubumaths/scripts/fiches/.venv/bin/python -I <fichier>`.
2. `pnpm check:ubumark <dossier>` : 0 problème.
3. `PYTHON_FICHES=/Users/david/Coding/js/ubumaths/scripts/fiches/.venv/bin/python pnpm fiche:verifier <dossier> "<titre>"`, et relire les pages PNG.
4. Rendre la liste des **écarts au plan** et toute erreur trouvée dans le plan.
