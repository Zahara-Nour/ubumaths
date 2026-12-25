# Conventions — grands classiques de « Loi binomiale », Terminale spécialité (T_SPE)

Démarche et pièges : `docs/pratiques/fiches-exercices.md` (§ 2.3, § 3, § 4, § 5 : à lire).
Syntaxe ubumark : `docs/systeme/ubumark.md`.
Disposition et style à imiter : `data/fiches/classiques-tspe-logarithme/` et `data/fiches/classiques-1spe-probabilites/` (md, sol, en,
sol-en, generic.txt, verif/assert_all.py, blocs ` ```barres `, ` ```courbe `, ` ```probtree `). Les mathématiques sont fixées par
`PLAN-EXERCICES.md` : rédiger, ne pas choisir un autre contenu.

## Programme (Tle spé, `src/lib/server/programmes/transcriptions/T_SPE.md`, « Succession d'épreuves indépendantes », lignes 614 à 643)

Chapitre de probabilités qui suit le dénombrement et précède sommes de variables aléatoires et loi des grands nombres.

- Disponible : tout le programme de 1re spé (probabilités conditionnelles, probabilités totales, variables aléatoires, espérance, variance) ;
  dénombrement (factorielle, combinaisons, symétrie, relation de Pascal) ; schéma de Bernoulli, loi binomiale ; récurrence, limites de suites et de
  fonctions, dérivation, logarithme ; Python.
- **Pas encore vu** : E(X) = np et V(X) = np(1 − p), linéarité de l'espérance, Bienaymé-Tchebychev, loi des grands nombres. Une espérance se
  calcule à partir de la loi (somme des valeurs fois leurs probabilités). Notation Σ : écrire les sommes avec des points de suspension.
- « Grands classiques » : rien d'autre que le disponible. Un élève de Terminale doit pouvoir tout faire seul, variantes autonomes comprises.
- « Pour aller plus loin » : l'outil neuf est **entièrement** expliqué dans l'énoncé avant de servir (y compris dans la variante
  autonome). Aucune connaissance du supérieur supposée. Un énoncé ne renvoie jamais à un autre exercice.

## Déjà en base, à ne pas refaire

« La surréservation », « Mélanger les prélèvements avant de dépister une maladie », « La planche de Galton », « Le pari du chevalier de Méré »,
« Le problème des partis », « Le dé est-il truqué ? ». Réservés à d'autres chapitres : naissances d'Arbuthnot, jury Castaneda, petits pois de Mendel, intervalle de
confiance d'un sondage (Terminale complémentaires) ; loi des grands nombres, dix rouges de suite (chapitre suivant).

## Écriture

- Consignes à l'infinitif. Anglais britannique scolaire dans `en/` et `sol-en/` (binomial distribution, Bernoulli trial, success, fair dice, best of three
  sets, juror, majority, with/without replacement, at least, at most).
- Deux ou trois phrases d'histoire ou de contexte au plus ; aucun fait historique incertain, aucune citation.
- `~…~` pour les calculs, `$…$` pour le reste (§ 4 de la démarche). Loi : `$\mathcal{B}(n\,;p)$` ;
  coefficient : `$\binom{n}{k}$` ; évènement : `$\{X\geqslant 2\}$`. Limites :
  `$\lim\limits_{x \to +\infty} f(x) = 0$`. Décimaux avec un POINT, dans les deux langues. Pas de crochets dans le texte brut (intervalle : `$[0\,;1]$`). Pas de
  `\quad`, `\boxed`, `\phantom`, `\varphi`, `\varepsilon` (font échouer tout le PDF), ni `\lfloor`, `\rfloor` (s'impriment en toutes lettres : dire « partie entière » en mots).
  Un produit de deux termes indicés s'écrit avec `\times`. Dans un même exercice, une lettre n'a qu'un sens.
- Loi binomiale justifiée à chaque fois : épreuve à deux issues, répétée n fois, identique et indépendante, X compte les succès. Variable aléatoire : une
  lettre qui n'est jamais P, E ou V. Toute probabilité obtenue à la calculatrice ou par programme est annoncée comme telle.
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
