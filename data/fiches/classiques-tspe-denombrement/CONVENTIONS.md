# Conventions — grands classiques de « Dénombrement », Terminale spécialité (T_SPE)

Démarche et pièges : `docs/pratiques/fiches-exercices.md` (§ 2.3, § 3, § 4, § 5 : à lire).
Syntaxe ubumark : `docs/systeme/ubumark.md` ; langage des figures : `docs/systeme/geometrie/dsl-builtins.md`.
Disposition et style à imiter : `data/fiches/classiques-tspe-logarithme/` (md, sol, en, sol-en, generic.txt,
verif/assert_all.py) et, pour les figures ` ```figure `, `data/fiches/classiques-1spe-probabilites/plus-loin/md/P01-guided.md`.
Les mathématiques sont fixées par `PLAN-EXERCICES.md` : rédiger, ne pas choisir un autre contenu.

## Programme (Tle spé, `src/lib/server/programmes/transcriptions/T_SPE.md`, « Combinatoire et dénombrement », lignes 183 à 215)

Neuvième chapitre de l'année, après toute l'analyse (récurrence, limites, continuité, convexité, logarithme, sinus et cosinus,
équations différentielles, calcul intégral avec intégration par parties).

- Disponible : tout le programme de 1re spé (probabilités conditionnelles, indépendance, variables aléatoires, espérance et sa linéarité),
  l'analyse de Terminale ; principes additif et multiplicatif, k-uplets, nombre de parties, k-uplets d'éléments distincts, n!, permutations,
  combinaisons, formules et symétrie des coefficients binomiaux, relation et triangle de Pascal ; Python.
- **Pas encore vu** : loi binomiale, sommes de variables aléatoires en général, inégalité de Bienaymé-Tchebychev, géométrie dans l'espace.
  Le mot « arrangement » n'est pas au programme : dire « k-uplet d'éléments distincts ». La notation Σ : écrire les sommes avec des
  points de suspension. Congruences : inconnues ; dire « reste de la division euclidienne ».
- « Grands classiques » : rien d'autre que le disponible. Un élève de Terminale doit pouvoir tout faire seul, variantes
  autonomes comprises. La formule du binôme n'est pas supposée connue : l'exercice C06 la fait démontrer.
- « Pour aller plus loin » : l'outil neuf est **entièrement** expliqué dans l'énoncé avant de servir (y compris dans une
  variante autonome). Aucune connaissance du supérieur supposée. Un énoncé ne renvoie jamais à un autre exercice.

## Déjà en base, à ne pas refaire

« Le triangle de Pascal » (construire et lire le triangle), « La planche de Galton » (1re spé), « Le nombre e, somme d'inverses de
factorielles », « Le paradoxe du grand-duc de Toscane ». Réservés à la loi binomiale : surréservation, sondages, répétition d'épreuves.

## Écriture

- Consignes à l'infinitif. Anglais britannique scolaire dans `en/` et `sol-en/` (« n choose k », ordered list / k-tuple, subset, arrangement of
  the letters, permutation, factorial, flush, straight, full house, four of a kind, three of a kind, two pairs, chord, pigeonhole principle).
- Un raisonnement de dénombrement **nomme l'objet compté** (k-uplet, k-uplet d'éléments distincts, permutation, combinaison) et dit
  quel principe s'applique (additif : cas disjoints ; multiplicatif : choix successifs dont le nombre ne dépend pas des précédents).
- Probabilité : dire l'univers et l'équiprobabilité avant de diviser.
- Deux ou trois phrases d'histoire ou de contexte au plus ; aucun fait historique incertain, aucune citation.
- `~…~` pour les calculs, `$…$` pour le reste (§ 4 de la démarche). Coefficient binomial : `$\dbinom{n}{k}$` en ligne isolée ou dans le texte,
  toujours entre `$`. Factorielle : `$n!$` entre `$`. Décimaux avec un POINT, dans les deux langues ; grands entiers `$2\,598\,960$`. Pas de
  crochets dans le texte brut. Pas de `\quad`, `\boxed`, `\phantom`, `\varphi`, `\varepsilon` (font échouer tout le PDF), ni `\lfloor`, `\rfloor`
  (dire « partie entière » en mots). Un produit de deux termes indicés s'écrit avec `\times`. Dans un même exercice, une lettre n'a qu'un sens.
- Listes : `1.` puis `   a. …` à la ligne ; affichage 1) a) ; renvois « question 2) b) ». Jamais de paragraphe collé après une liste à puces (V388).
- Calcul de plus de ~35 caractères ou plus de 2 « = » : `align*` à une seule colonne d'alignement. Colonne étroite au PDF :
  couper les lignes longues.
- Tableaux : formules des cellules en `$…$` ; au plus 6 colonnes.
- Python : bloc ` ```python `, lignes courtes ; dans le texte, identifiants entre backticks. Tout programme donné ou attendu
  est exécuté dans `assert_all.py`.
- Figure : bloc natif ` ```figure ` ou ` ```barres ` (4 couleurs au plus, noms de la palette), seulement si le plan le dit, avec une
  `description:`. Une figure d'énoncé ne donne aucune réponse. Pas d'image externe.
- Corrigé complet : chaque étape justifiée, conclusion en français. Commencer par une phrase qui dit l'idée. N'arrondir qu'à la fin ;
  distinguer `=` et `\approx`.
- Version guidée : 6 questions au plus, sous-questions courtes. Si le plan est plus riche, garder tout mais en regroupant.

## Fichiers

`md/<CLÉ>-guided.md` pour tous ; `<CLÉ>-autonomous.md` seulement si le plan l'indique (A) : même problème, 2 à 4
questions ouvertes, corrigé propre. Mêmes noms dans `sol/`, `en/`, `sol-en/`. `plan.json` et `chapitre.json` sont déjà
écrits : ne pas les modifier. `generic.txt` : « CLÉ: f,g » ; déclarer une lettre annule la liste par défaut (f, g, h, u, v, w…) : les citer toutes.

## Vérifications obligatoires (avant de rendre)

1. `verif/assert_all.py` : une assertion par résultat des corrigés (`Fraction`, `math`, `itertools` ; pas de sympy dans ce venv), par énumération
   directe chaque fois que c'est possible, programmes exécutés compris.
   `/Users/david/Coding/js/ubumaths/scripts/fiches/.venv/bin/python -I <fichier>`.
2. `pnpm check:ubumark <dossier>` : 0 problème.
3. Rendre la liste des **écarts au plan** et toute erreur trouvée dans le plan.
