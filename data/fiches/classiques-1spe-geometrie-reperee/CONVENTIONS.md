# Conventions — grands classiques de « Géométrie repérée », 1re spécialité (1_SPE)

Démarche et pièges : `docs/pratiques/fiches-exercices.md` (§ 2.3, § 3, § 4, § 5 : à lire).
Syntaxe ubumark : `docs/systeme/ubumark.md` (bloc ` ```figure ` compris) ; figures : `docs/systeme/geometrie/dsl-builtins.md`.
Disposition et style à imiter : `data/fiches/classiques-1spe-suites/` (md, sol, en, sol-en, generic.txt,
verif/assert_all.py), validé par David. Les mathématiques sont fixées par `PLAN-EXERCICES.md` : rédiger, ne pas
choisir un autre contenu.

## Programme (1re spé, `src/lib/server/programmes/transcriptions/1_SPE.md`, « Géométrie repérée »)

- Disponible : repère orthonormé, milieu, distance, équations de droites (réduite, cartésienne), vecteur directeur, vecteur
  normal, projeté orthogonal d'un point sur une droite, équation de cercle (x − a)² + (y − b)² = R², forme canonique pour
  trouver centre et rayon ; produit scalaire (déjà vu), orthogonalité, ensemble des M tels que MA·MB = 0 (cercle de diamètre
  [AB]) ; second degré ; Pythagore, inégalité triangulaire ; valeur absolue comme distance ; Python.
- **Pas disponible en 1re** : géométrie dans l'espace avec des coordonnées, équation de plan, de sphère, d'ellipse ;
  représentation paramétrique ; formule de la distance d'un point à une droite (elle se DÉMONTRE dans C04) ;
  homothéties (ne pas s'appuyer dessus) ; nombres complexes ; PGCD et arithmétique de Terminale expertes.
- « Grands classiques » : rien d'autre que le disponible. Un élève de 1re doit pouvoir tout faire seul, variantes
  autonomes comprises.
- « Pour aller plus loin » : l'outil neuf est **entièrement** expliqué dans l'énoncé avant de servir (y compris dans la
  variante autonome), avec un petit exemple ou une question d'entraînement. Aucune connaissance de Terminale supposée.
- Un énoncé ne renvoie jamais à un autre exercice de la fiche.

## Déjà en base, à ne pas refaire

« À égale distance d'un point et d'une droite » (parabole), « Le symétrique d'un point et le plus court chemin », « Le cercle
circonscrit », « Les hauteurs d'un triangle », « Tangente à un cercle », « Le phare et le bateau », « Zone de couverture d'une
antenne », « Un cercle et une parabole », « Ensembles de points », « Médiatrice d'un segment », « Théorème de Viviani » ; en
Terminale : « Trois plans médiateurs et le centre d'une sphère », « Le point équidistant de quatre points de l'espace ». Réservés au
chapitre Produit scalaire (autre lot) : la droite d'Euler, le centre de gravité, la puissance d'un point.

## Écriture

- Consignes à l'infinitif. Anglais britannique scolaire dans `en/` et `sol-en/`.
- Deux ou trois phrases d'histoire ou de contexte au plus ; aucun fait historique incertain, aucune citation.
- `~…~` pour les calculs, `$…$` pour le reste (§ 4 de la démarche). Décimaux avec un POINT, dans les deux langues. Pas de
  crochets dans le texte brut (segment, intervalle : `$[AB]$`). Pas de `\quad`, `\boxed`, `\phantom`, `\varphi`.
- Points à prime (A′, B′, F′) et segments, droites, vecteurs : toujours en `$…$`. `generic.txt` reste vide s'il n'y a
  aucune fonction.
- Listes : `1.` puis `   a. …` à la ligne ; affichage 1) a) ; renvois « question 2) b) ».
- Calcul de plus de ~35 caractères ou plus de 2 « = » : `align*`.
- Python : bloc ` ```python ` ; dans le texte, identifiants entre backticks. Tout programme donné ou attendu est exécuté
  dans `assert_all.py`.
- Figure : bloc natif ` ```figure ` (4 couleurs au plus, noms de la palette). Une figure d'énoncé ne donne
  aucune réponse. Pas d'image externe. Unités égales sur les deux axes quand un angle ou une symétrie se voit.
- Corrigé complet : chaque étape justifiée, équivalences écrites quand on cherche un ensemble de points (les deux
  sens), conclusion en français. Commencer par une phrase qui dit l'idée.

## Fichiers

`md/<CLÉ>-guided.md` pour tous ; `<CLÉ>-autonomous.md` seulement si le plan l'indique (A) : même problème, 2 à 4
questions ouvertes, corrigé propre. Mêmes noms dans `sol/`, `en/`, `sol-en/`. `plan.json` et `chapitre.json` sont déjà
écrits : ne pas les modifier.

## Vérifications obligatoires (avant de rendre)

1. `verif/assert_all.py` : une assertion par résultat des corrigés (sympy, Fraction), programmes exécutés compris.
2. `pnpm check:ubumark <dossier>` : 0 problème.
3. Rendre la liste des **écarts au plan** et toute erreur trouvée dans le plan.
