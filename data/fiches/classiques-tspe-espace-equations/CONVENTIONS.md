# Conventions — grands classiques de « De la figure aux calculs : représenter les objets de l'espace par des équations », Terminale spécialité (T_SPE)

Démarche et pièges : `docs/pratiques/fiches-exercices.md` (§ 2.3, § 3, § 4, § 5 : à lire).
Syntaxe ubumark : `docs/systeme/ubumark.md` (bloc ` ```solide ` vers la ligne 2949, réglages dans `src/lib/block-catalog/solide.ts`) ; langage des
figures planes ` ```figure ` : `docs/systeme/geometrie/dsl-builtins.md`. Disposition et style à imiter : `data/fiches/classiques-tspe-espace-produit-scalaire/`
(md, sol, en, sol-en, generic.txt, verif/assert_all.py, verif/figures.py), le chapitre précédent. Les mathématiques sont fixées par
`PLAN-EXERCICES.md` : rédiger, ne pas choisir un autre contenu.

## Programme (Tle spé, `src/lib/server/programmes/transcriptions/T_SPE.md`, « Représentations paramétriques et équations cartésiennes », lignes 281 à 308)

C'est le dernier chapitre de géométrie dans l'espace : il suit « les vecteurs » et « le produit scalaire ».

- Disponible : tout le programme de 1re spé ; vecteurs, droites, plans, bases et repères de l'espace, positions relatives ; produit scalaire dans l'espace, norme, distance,
  orthogonalité, vecteur normal, projeté orthogonal sur une droite et sur un plan ; représentation paramétrique d'une droite, équation cartésienne d'un plan, systèmes linéaires
  dans des cas simples ; limites de fonctions, intégrales.
- **Pas disponible** (approfondissement ou hors programme) : équation d'une sphère, plan tangent, intersection d'une sphère et d'un plan ou d'une droite, produit vectoriel, produit mixte, déterminant, matrices,
  coniques, homothéties de l'espace. Dans « Pour aller plus loin », les expliquer entièrement ; dans « Grands classiques », ne pas s'en servir (sauf C01, où une sphère est
  seulement « les points à la distance r du centre »).
- L'intersection de deux plans est un approfondissement : en C04, l'énoncé guide sa recherche (poser x = t) et son résultat est à vérifier par substitution.
- « Grands classiques » : un élève de Terminale doit pouvoir tout faire seul, variantes autonomes comprises.
- « Pour aller plus loin » : l'outil neuf est **entièrement** expliqué dans l'énoncé avant de servir (y compris dans une
  variante autonome). Aucune connaissance du supérieur supposée. Un énoncé ne renvoie jamais à un autre exercice.

## Déjà en base, à ne pas refaire

« La distance d'un point à une droite » (1re spé, plan : C01 en est l'analogue dans l'espace, ne pas y renvoyer), « La distance entre deux droites non coplanaires » (bac, sans produit vectoriel),
« Deux plans tangents à une même sphère » (bac), « Trois plans qui partagent une droite » (bac), « Le plan médiateur et la sphère », « La sphère circonscrite à un tétraèdre », « Un théorème de Pythagore
pour un tétraèdre », « L'ellipse du jardinier » (équation bifocale démontrée), « Le miroir parabolique », « Les tangentes à l'hyperbole », « Le théorème de Desargues », « Un plan qui coupe un cube en
hexagone ». Aucun énoncé ne reprend leurs données.

## Écriture

- Consignes à l'infinitif. Anglais britannique scolaire dans `en/` et `sol-en/` (Cartesian equation, parametric equations, normal vector, direction vector, orthogonal projection, distance from a point to a plane, shadow, vanishing point, picture plane, horizon line, sheaf / sheaves, simultaneous equations, vector product, tangent plane, cone, generator line, ellipse, parabola, hyperbola, foci).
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
