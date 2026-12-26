# Conventions — grands classiques de « Loi binomiale », Terminale complémentaires (T_COMP)

Démarche et pièges : `docs/pratiques/fiches-exercices.md` (§ 2.3, § 3, § 4, § 5 : à lire).
Syntaxe ubumark : `docs/systeme/ubumark.md`. Disposition et style à imiter : `data/fiches/classiques-tcomp-logarithme/classiques/` et, pour
l'écriture de la loi binomiale (barres, tableaux, programmes), `data/fiches/classiques-tspe-loi-binomiale/` (md, sol, en, sol-en,
generic.txt, verif/assert_all.py). Les mathématiques sont fixées par `PLAN-EXERCICES.md` : rédiger, ne pas choisir un autre contenu.

## Programme (`src/lib/server/programmes/transcriptions/T_COMP.md` : lois discrètes, lignes 526 à 552 ; thème « Répétition d'expériences indépendantes, échantillonnage », lignes 272 à 299)

Septième chapitre de l'année, après suites, continuité, convexité, logarithme, primitives et intégration. Public : élèves qui n'ont pas gardé la
spécialité (économie, médecine, sciences sociales) : phrases simples, calculs courts, chaque nombre interprété.

- Disponible : tout le programme de 1re spé (probabilités conditionnelles, probabilités totales, indépendance, variables aléatoires, espérance, écart type, second
  degré, Python) ; logarithme népérien et seuils avec ln(qⁿ) = n ln q ; schéma de Bernoulli, coefficients binomiaux (définis par les chemins d'un arbre, triangle de
  Pascal, symétrie), loi binomiale : expression, E(X) = np et σ(X) = √(np(1 − p)) (admis), P(X = k) et P(X ≤ k) à la calculatrice ou par un logiciel,
  intervalle [a ; b] de probabilité au moins 1 − α.
- **Pas encore vu** : loi géométrique, lois à densité, ajustement. **Pas au programme** : factorielle et formule des combinaisons, loi des grands nombres,
  Bienaymé-Tchebychev, loi normale, V(aX + b), récurrence, test du khi-deux.
- « Grands classiques » : rien d'autre que le disponible ; un élève doit pouvoir tout faire seul, variantes autonomes comprises.
- « Pour aller plus loin » : l'outil neuf est **entièrement** expliqué dans l'énoncé avant de servir, variante autonome comprise ; ce qui est admis est dit admis.

## Déjà en base ou réservé, à ne pas refaire

« Le dé est-il truqué ? », « Le contrôle qualité », « Le sachet de graines », « La surréservation », « Combien de personnes interroger pour un sondage ? » (Terminale spécialité, avec Bienaymé-Tchebychev),
« Le théorème du jury de Condorcet ». Réservé à la loi géométrique : naissances jusqu'à la première fille. Un énoncé ne renvoie jamais à un autre exercice.

## L'intervalle, toujours dit de la même façon

Dans chaque énoncé qui s'en sert, donner la règle : a est le plus petit entier tel que P(X ≤ a) > 0.025, b le plus petit entier tel que P(X ≤ b) ≥ 0.975 ; alors P(a ≤ X ≤ b) ≥ 0.95. Si la
valeur observée est hors de `$[a\,;b]$`, on rejette le modèle, au risque d'environ 5 % (au plus) de se tromper quand il est vrai ; si elle est dedans, on ne le
rejette pas, ce qui ne prouve **pas** qu'il est vrai. a et b se trouvent à la calculatrice ou au logiciel : le corrigé donne les quatre valeurs qui les justifient (P(X ≤ a − 1), P(X ≤ a), P(X ≤ b − 1), P(X ≤ b)).
Ne pas écrire « intervalle de fluctuation asymptotique », ni « statistiquement significatif ». Un écart à l'espérance se compte aussi en écarts types.

## Écriture

- Consignes à l'infinitif. Anglais britannique scolaire dans `en/` et `sol-en/` (binomial distribution, Bernoulli trial, success, standard deviation, grand jury, seed, round / wrinkled,
  opinion poll, confidence interval). Deux ou trois phrases de contexte au plus ; aucun autre fait historique que ceux du plan ; pas de citation.
- Ton factuel et respectueux sur les personnes : « d'origine mexicaine » (anglais : Mexican-American) ; aucun commentaire sur l'accusé ni sur une culpabilité.
- `~…~` pour les calculs, `$…$` pour le reste (§ 4 de la démarche). Loi : `$\mathcal{B}(n\,;p)$` ; évènement : `$\{X\geqslant 2\}$`. Écart type : `$\sigma(X)$`. Décimaux avec un POINT, dans les deux langues. Pas de crochets
  dans le texte brut (intervalle : `$[0\,;1]$`). Pas de `\quad`, `\boxed`, `\phantom`, `\varphi`, `\varepsilon` (ils font échouer tout le PDF), ni `\lfloor`, `\rfloor`. Un produit de deux termes
  indicés s'écrit avec `\times`. Dans un même exercice, une lettre n'a qu'un sens. Une variable aléatoire n'est jamais P, E ni V ; `e` est lu comme le nombre d'Euler.
- Loi binomiale justifiée à chaque fois : épreuve à deux issues, répétée n fois, identique et indépendante, X compte les succès. Toute valeur obtenue à la calculatrice ou au logiciel est annoncée comme telle.
- Grandes et petites puissances : écriture scientifique `$2.07\times10^{-25}$`.
- Listes : `1.` puis `   a. …` à la ligne ; affichage 1) a) ; renvois « question 2) b) ». Jamais de paragraphe collé après une liste à puces.
- Calcul de plus de ~35 caractères ou plus de 2 « = » : `align*` à une seule colonne d'alignement ; couper les lignes longues.
- Tableaux markdown : formules des cellules en `$…$` ; 6 colonnes au plus.
- Figures : blocs natifs seulement, là où le plan le dit, avec une `description`. Une figure d'énoncé ne donne aucune réponse.
- Programmes Python : courts, exécutés dans `verif/`, avec les seuls outils du lycée (`comb` de `math`, `random`) ; expliquer `comb(n, k)` en une phrase.
- Corrigé complet : commencer par une phrase qui dit l'idée ; hypothèses vérifiées ; conclusion en français (que veut dire le nombre trouvé ?). N'arrondir qu'à la fin ; distinguer `=` et `\approx`.

## Fichiers

`md/<CLÉ>-guided.md` et `md/<CLÉ>-autonomous.md` (même problème, 3 à 5 questions ouvertes, corrigé propre). Mêmes noms dans
`sol/`, `en/`, `sol-en/`. `generic.txt` : « CLÉ: f,g » ; déclarer une lettre annule la liste par défaut (f, g, h, u, v, w…) : les citer toutes.
`plan.json` et `chapitre.json` sont déjà écrits : ne pas les modifier.

## Vérifications obligatoires (avant de rendre)

1. `verif/assert_all.py` : une assertion par résultat des corrigés (`Fraction`, `Decimal`, `math` ; pas de sympy), programmes des élèves compris. Il doit finir en moins de 30 secondes
   (n = 14 000 : passer par `lgamma`, pas par des fractions). `/Users/david/Coding/js/ubumaths/scripts/fiches/.venv/bin/python -I <fichier>`.
2. `pnpm check:ubumark <dossier>` : 0 problème.
3. Rendre la liste des **écarts au plan** et toute erreur trouvée dans le plan.
