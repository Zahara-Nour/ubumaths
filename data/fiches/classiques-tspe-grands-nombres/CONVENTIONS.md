# Conventions — grands classiques de « Loi des grands nombres », Terminale spécialité (T_SPE)

Démarche et pièges : `docs/pratiques/fiches-exercices.md` (§ 2.3, § 3, § 4, § 5 : à lire).
Syntaxe ubumark : `docs/systeme/ubumark.md`.
Disposition et style à imiter : `data/fiches/classiques-tspe-loi-binomiale/` (chapitre voisin, à suivre de près) et `data/fiches/classiques-1spe-probabilites/` (md, sol, en,
sol-en, generic.txt, verif/assert_all.py, blocs ` ```barres `, ` ```courbe `, ` ```probtree `). Les mathématiques sont fixées par
`PLAN-EXERCICES.md` : rédiger, ne pas choisir un autre contenu.

## Programme (Tle spé, `src/lib/server/programmes/transcriptions/T_SPE.md`, « Sommes de variables aléatoires » et « Concentration, loi des grands nombres », lignes 645 à 720)

Dernier chapitre de probabilités, après la loi binomiale.

- Disponible : tout le programme de 1re spé (probabilités conditionnelles, variables aléatoires, espérance, variance, formule de König-Huygens) ; dénombrement ;
  loi binomiale ; linéarité de l'espérance pour des variables **quelconques** ; `V(X + Y) = V(X) + V(Y)` pour des variables **indépendantes** (admis) ;
  `V(aX) = a²V(X)` ; espérance np et variance np(1 − p) de la loi binomiale ; échantillon, somme S_n, moyenne M_n ; inégalité de Bienaymé-Tchebychev ;
  inégalité de concentration ; loi des grands nombres ; récurrence, limites, dérivation, exponentielle, équations différentielles y' = ay, calcul intégral ; Python.
- Hors programme : covariance, `E(XY) = E(X)E(Y)`, loi normale, densité, intervalle de confiance, fonction génératrice (mot à ne pas employer).
  L'indépendance de variables aléatoires n'est jamais à justifier : elle est donnée par le modèle (épreuves indépendantes), ou niée sur un exemple.
- « Grands classiques » : rien d'autre que le disponible. Un élève de Terminale doit pouvoir tout faire seul, variantes autonomes comprises.
- « Pour aller plus loin » : l'outil neuf est **entièrement** expliqué dans l'énoncé avant de servir (y compris dans la variante
  autonome). Aucune connaissance du supérieur supposée. Un énoncé ne renvoie jamais à un autre exercice.

## Déjà en base, à ne pas refaire

« L'inégalité de Bienaymé-Tchebychev » (1re : démonstration, dé, farine, pièce), « Les dérangements : personne ne reprend son chapeau » (nombre D(n)),
« Doubler sa mise à chaque perte », « La ruine du joueur », « La planche de Galton », « Linéarité de l'espérance ». Réservé à la Terminale complémentaires :
l'intervalle de confiance d'un sondage.

## Écriture

- Consignes à l'infinitif. Anglais britannique scolaire dans `en/` et `sol-en/` (random variable, mean / expected value, variance, standard deviation, linearity of expectation, sample,
  law of large numbers, Bienaymé-Chebyshev inequality, poll, envelope, basket, investment, needle, floorboards).
- Deux ou trois phrases d'histoire ou de contexte au plus ; aucun fait historique incertain, aucune citation.
- `~…~` pour les calculs, `$…$` pour le reste (§ 4 de la démarche). Loi : `$\mathcal{B}(n\,;p)$` ;
  coefficient : `$\binom{n}{k}$` ; évènement : `$\{X\geqslant 2\}$`. Limites :
  `$\lim\limits_{x \to +\infty} f(x) = 0$`. Décimaux avec un POINT, dans les deux langues. Pas de crochets dans le texte brut (intervalle : `$[0\,;1]$`). Pas de
  `\quad`, `\boxed`, `\phantom`, `\varphi`, `\varepsilon` (font échouer tout le PDF), ni `\lfloor`, `\rfloor` (s'impriment en toutes lettres : dire « partie entière » en mots).
  Un « point d'exclamation égal » (`4!=24`) est lu « ≠ » (V392) : écrire `$4! = 24$` avec des espaces, ou en mots. Un produit de deux termes indicés s'écrit avec `\times`. Dans un même exercice, une lettre n'a qu'un sens.
- Chaque usage de V(X + Y) = V(X) + V(Y) rappelle l'indépendance ; chaque usage de la linéarité peut dire qu'elle n'en a pas besoin. Loi binomiale justifiée. Bienaymé-Tchebychev : nommer
  la variable, son espérance, sa variance et δ (`$\delta$`), avec l'inégalité large `$\geqslant$`. Variable aléatoire : une lettre qui n'est jamais P, E ou V. Toute probabilité obtenue à la calculatrice ou par programme est annoncée comme telle.
- Chaque limite dit d'où elle vient.
- Listes : `1.` puis `   a. …` à la ligne ; affichage 1) a) ; renvois « question 2) b) ». Jamais de paragraphe collé après une liste à puces (V388).
- Calcul de plus de ~35 caractères ou plus de 2 « = » : `align*` à une seule colonne d'alignement. Colonne étroite au PDF :
  couper les lignes longues.
- Python : bloc ` ```python `, lignes courtes ; dans le texte, identifiants entre backticks. Tout programme donné ou attendu
  est exécuté dans `assert_all.py`.
- Figure : bloc natif ` ```figure `, ` ```courbe `, ` ```line ` ou ` ```barres ` (4 couleurs au plus, noms de la palette), seulement si le plan le dit.
  Une figure d'énoncé ne donne aucune réponse. Pas d'image externe.
- Corrigé complet : chaque étape justifiée, théorème nommé avec ses hypothèses vérifiées, conclusion en français. Commencer
  par une phrase qui dit l'idée. N'arrondir qu'à la fin ; distinguer `=` et `\approx`.
- Version guidée : 6 questions au plus, sous-questions comprises dans des listes courtes. Si le plan est plus riche, garder tout mais en regroupant.

## Fichiers

`md/<CLÉ>-guided.md` pour tous ; `<CLÉ>-autonomous.md` seulement si le plan l'indique (A) : même problème, 2 à 4
questions ouvertes, corrigé propre. Mêmes noms dans `sol/`, `en/`, `sol-en/`. `plan.json` et `chapitre.json` sont déjà
écrits : ne pas les modifier. `generic.txt` : « CLÉ: f,g » ; déclarer une lettre annule la liste par défaut (f, g, h, u, v, w…) : les citer toutes.

## Vérifications obligatoires (avant de rendre)

1. `verif/assert_all.py` : une assertion par résultat des corrigés (`Fraction`, `Decimal`, `math` ; pas de sympy dans ce venv), programmes exécutés compris.
   `/Users/david/Coding/js/ubumaths/scripts/fiches/.venv/bin/python -I <fichier>`.
2. `pnpm check:ubumark <dossier>` : 0 problème.
3. Rendre la liste des **écarts au plan** et toute erreur trouvée dans le plan.
