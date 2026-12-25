# Conventions — grands classiques de « Décrire un déplacement : les vecteurs », Seconde (2)

Démarche et pièges : `docs/pratiques/fiches-exercices.md` (§ 2.3, § 4, § 5 : à lire).
Syntaxe ubumark : `docs/systeme/ubumark.md` (bloc `figure`) ; langage des figures : `docs/systeme/geometrie/dsl-builtins.md` (`vecteur(A, B)`, § 6 pour les textes).
Disposition et style à imiter : `data/fiches/classiques-2de-variations/` (niveau de langue, outil neuf expliqué, figures) ; écriture des vecteurs et des
démonstrations : `data/fiches/classiques-tspe-espace-vecteurs/classiques/` (surtout C02, Varignon dans l'espace : même style, niveau plus bas ici).
Les mathématiques sont fixées par `PLAN-EXERCICES.md` : rédiger, ne pas choisir un autre contenu.

## Programme (2de, `src/lib/server/programmes/transcriptions/2.md`, lignes 362 à 430)

**Neuvième chapitre de l'année** : après nombres réels, multiples, calcul algébrique, équations, fonctions (notion, variations, référence), tableaux de signes ; **avant** droites du plan.

- Disponible : tout le collège (Pythagore, Thalès et sa réciproque, droite des milieux, parallélogrammes et leurs diagonales, triangles égaux et semblables, aires, translation, sinus et cosinus dans le triangle rectangle) ;
  identités remarquables, équations du premier degré, inégalités ; **ce chapitre** : égalité de vecteurs et parallélogramme, somme, relation de Chasles, opposé, produit par un réel, colinéarité, combinaison de deux vecteurs non
  colinéaires, caractérisations du milieu, coordonnées, norme, distance, coordonnées du milieu, déterminant (base orthonormée seulement), alignement, parallélisme.
- **Pas encore vu** : équation de droite, vecteur directeur, système de deux équations comme méthode, produit scalaire, vecteur normal, barycentre, centre de gravité, homothétie comme outil, rotation comme transformation à formules, symboles ∀ et ∃.
- Droites perpendiculaires : par Pythagore ou des angles, jamais par un critère sur les coordonnées. « Deux droites parallèles, l'une perpendiculaire à une troisième… » est disponible.
- « Grands classiques » : rien d'autre que le disponible ; faisable seul, variantes autonomes comprises.
- « Pour aller plus loin » : l'outil neuf est **entièrement** expliqué dans l'énoncé, avec un exemple, avant de servir, **y compris dans la variante autonome**. Un énoncé ne renvoie jamais à un autre exercice.
- **Niveau de langue** : phrases courtes, un exemple numérique avant chaque cas général, au plus deux lettres neuves par question. Pas de jargon.

## Déjà en base, à ne pas refaire

« Le théorème de Varignon dans l'espace » (Tle), « Le barycentre », « Le centre de gravité d'un triangle », « La droite d'Euler », « Les hauteurs d'un triangle » (1re), « Le trajet du maître-nageur » (temps minimal, Tle).
Ne pas dire « barycentre » ni « centre de gravité ». Réservé au chapitre « Droites » : tout ce qui demande une équation de droite.

## Écriture

- Consignes à l'infinitif. Anglais britannique scolaire dans `en/` et `sol-en/` (vector, collinear vectors, midpoint, parallelogram, rhombus, trapezium, displacement, stream, heading, magnitude, right-angle turn, concurrent, aligned).
- Deux ou trois phrases de contexte au plus ; aucun fait historique incertain, aucune citation. Seuls faits admis : ceux du plan.
- **Données fictives** : aucune marque, aucun nom de personne privée. Tournures neutres, sans genre imposé à l'élève.
- Vecteurs : `$\overrightarrow{AB}$`, `$\vec{u}$`, vecteur nul `$\vec{0}$`. Distinguer toujours le vecteur `$\overrightarrow{AB}$` et la longueur `$AB$` ; l'écrire en toutes lettres quand une égalité porte sur des longueurs. Les égalités du plan notées « vect. » sont
  vectorielles : mettre les flèches. Coordonnées dans le texte : `$\overrightarrow{IJ}(3\,;4)$` ; points : `$I(4\,;1)$`.
- `~…~` pour les calculs de nombres, `$…$` pour le reste (§ 4 de la démarche). Décimaux avec un POINT, dans les deux langues. Pas de crochets dans le texte brut (segment : `$[AB]$`).
  Pas de `\quad`, `\boxed`, `\phantom`, `\varphi`, `\varepsilon` (font échouer le PDF). Dans un même exercice, une lettre n'a qu'un sens.
- Listes : `1.` puis `   a. …` à la ligne ; affichage 1) a) ; renvois « question 2) b) ». Jamais « 1. a. texte », jamais de paragraphe collé après une liste à puces (V388).
- Calcul de plus de ~35 caractères ou plus de 2 « = » : `align*` à une seule colonne d'alignement. Colonne étroite au PDF : couper les lignes longues (les flèches élargissent).
- Figure : bloc natif ` ```figure ` (4 couleurs au plus, noms de la palette), `taille:` et `description:` compris. Repère orthonormé visuel (pas de figure déformée) ; étiquettes qui ne touchent aucun trait. Une figure d'énoncé ne donne aucune
  réponse. Pas d'image externe. Coordonnées des figures calculées et contrôlées dans `assert_all.py`.
- Corrigé complet : commencer par une phrase qui dit l'idée, justifier chaque étape, nommer la propriété, conclure en français. Distinguer `=` et `\approx`.
- Version guidée : 6 questions au plus, sous-questions courtes. Si le plan est plus riche, garder tout mais en regroupant.

## Fichiers

`md/<CLÉ>-guided.md` pour tous ; `<CLÉ>-autonomous.md` si le plan l'indique (A) : même problème, 2 à 4 questions ouvertes, corrigé propre. Mêmes noms dans `sol/`, `en/`, `sol-en/`. `plan.json` et `chapitre.json` sont déjà écrits : ne pas les
modifier. `generic.txt` : « CLÉ: f,g » ; déclarer une lettre annule la liste par défaut (f, g, h, u, v, w…) : les citer toutes. Fichier vide si aucune.

## Vérifications obligatoires (avant de rendre)

1. `verif/assert_all.py` : une assertion par résultat des corrigés (bibliothèque standard seulement, `Fraction` pour l'exact), coordonnées des figures comprises.
   `/Users/david/Coding/js/ubumaths/scripts/fiches/.venv/bin/python -I <fichier>`.
2. `pnpm check:ubumark <dossier>` : 0 problème.
3. `PYTHON_FICHES=/Users/david/Coding/js/ubumaths/scripts/fiches/.venv/bin/python pnpm fiche:verifier <dossier> "<titre>"`, et regarder les pages PNG, figures comprises, dans les deux langues.
4. Rendre la liste des **écarts au plan** et toute erreur trouvée dans le plan.
