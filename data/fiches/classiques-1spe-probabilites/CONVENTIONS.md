# Conventions — grands classiques de « Probabilités », 1re spécialité (1_SPE)

Démarche et pièges : `docs/pratiques/fiches-exercices.md` (§ 2.3, § 3, § 4, § 5 : à lire).
Syntaxe ubumark : `docs/systeme/ubumark.md` (blocs ` ```probtree `, ` ```barres `, ` ```loi `, ` ```figure `).
Disposition et style à imiter : `data/fiches/classiques-1spe-derivation/` et `data/fiches/classiques-1spe-suites/`
(md, sol, en, sol-en, generic.txt, verif/assert_all.py, verif/figures.py). Les mathématiques sont fixées par
`PLAN-EXERCICES.md` : rédiger, ne pas choisir un autre contenu.

## Programme (1re spé, `src/lib/server/programmes/transcriptions/1_SPE.md`, « Probabilités et statistiques »)

- Disponible : probabilités conditionnelles, arbres pondérés, formule des probabilités totales, indépendance ; succession
  d'épreuves indépendantes (arbre complet pour 4 épreuves au plus) ; variable aléatoire, loi, espérance, variance, écart
  type, linéarité de l'espérance, König-Huygens ; jeu équitable ; simulation et fonctions Python, listes ; écart entre
  moyenne d'un échantillon et espérance comparé à 2σ/√n ; suites arithmétiques et géométriques, leurs sommes ; second degré.
- **Pas disponible** : coefficients binomiaux, loi binomiale, factorielles, combinaisons ; Bienaymé-Tchebychev, loi des
  grands nombres comme théorème ; variance d'une somme ; logarithme ; raisonnement par récurrence ; limites (écrire « se
  rapproche de », « dépasse tout nombre ») ; univers infini.
- Plus de 4 épreuves indépendantes : seulement « aucun succès en n épreuves », de probabilité qⁿ. L'énoncé rappelle que
  l'on multiplie les probabilités le long du chemin.
- « Grands classiques » : rien d'autre que le disponible. Un élève de 1re doit pouvoir tout faire seul, variantes
  autonomes comprises.
- « Pour aller plus loin » : l'outil neuf est **entièrement** expliqué dans l'énoncé avant de servir (y compris dans la
  variante autonome), avec une question d'entraînement. Aucune connaissance de Terminale supposée. Un énoncé ne renvoie
  jamais à un autre exercice de la fiche.

## Déjà en base, à ne pas refaire

« Une marche aléatoire » (pion, 2 puis 4 étapes, p quelconque), « Monte-Carlo : aire sous la parabole et π ». Réservés à
d'autres chapitres, n'en pas parler : Monty Hall, les deux enfants, Simpson, le test de dépistage (2de) ; anniversaires,
dérangements (Tle spé) ; collectionneur de vignettes, loi géométrique, « Galton : les enfants des grands » (Tle comp.).

## Écriture

- Consignes à l'infinitif. Anglais britannique scolaire dans `en/` et `sol-en/` (random variable, expected value, standard
  deviation, stake, tree diagram, fair game).
- Deux ou trois phrases d'histoire ou de contexte au plus ; aucun fait historique incertain, aucune citation. Rien qui
  encourage le jeu d'argent : la conclusion dit ce que l'espérance montre.
- `~…~` pour les calculs, `$…$` pour le reste (§ 4 de la démarche). Décimaux avec un POINT, dans les deux langues. Pas de
  crochets dans le texte brut. Pas de `\quad`, `\boxed`, `\phantom`, `\varphi`. Dans un même exercice, une lettre n'a
  qu'un sens. Variable aléatoire : lettre parlante (S somme, G gain), jamais P, E ou V.
- Valeur exacte d'abord (fraction), valeur approchée ensuite, avec `\approx`.
- Listes : `1.` puis `   a. …` à la ligne ; affichage 1) a) ; renvois « question 2) b) ».
- Calcul de plus de ~35 caractères ou plus de 2 « = » : `align*`, une seule colonne d'alignement (V381). Colonne étroite au
  PDF : couper les lignes longues, celles de Python comprises (V382).
- Tableaux : formules en `$…$`, 6 colonnes de valeurs au plus. Arbre : 3 épreuves au plus en arbre complet.
- Python : bloc ` ```python ` ; dans le texte, identifiants entre backticks. Tout programme est exécuté dans
  `assert_all.py` (graine fixée pour une simulation). Un résultat de simulation cité est présenté comme un exemple.
- Une figure, un arbre ou un diagramme d'énoncé ne donne aucune réponse. 4 couleurs au plus. Pas d'image externe.
- Corrigé complet : chaque étape justifiée (indépendance, équiprobabilité dites), conclusion en français. Commencer par une
  phrase qui dit l'idée.

## Fichiers

`md/<CLÉ>-guided.md` pour tous ; `<CLÉ>-autonomous.md` seulement si le plan l'indique (A) : même problème, 2 à 4
questions ouvertes, corrigé propre. Mêmes noms dans `sol/`, `en/`, `sol-en/`. `plan.json` et `chapitre.json` sont déjà
écrits : ne pas les modifier.

## Vérifications obligatoires (avant de rendre)

1. `verif/assert_all.py` : une assertion par résultat des corrigés (Fraction, sympy), programmes exécutés compris.
2. `pnpm check:ubumark <dossier>` : 0 problème.
3. Rendre la liste des **écarts au plan** et toute erreur trouvée dans le plan.
