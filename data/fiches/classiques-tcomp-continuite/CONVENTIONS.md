# Conventions — grands classiques de « Continuité », Terminale complémentaires (T_COMP)

Démarche et pièges : `docs/pratiques/fiches-exercices.md` (§ 2.3, § 3, § 4, § 5 : à lire).
Syntaxe ubumark : `docs/systeme/ubumark.md` (bloc ` ```courbe ` : vers la ligne 1030) ; langage des figures :
`docs/systeme/geometrie/dsl-builtins.md`. Disposition et style à imiter : `data/fiches/classiques-tspe-continuite/`
(md, sol, en, sol-en, generic.txt, verif/assert_all.py). Les mathématiques sont fixées par `PLAN-EXERCICES.md` :
rédiger, ne pas choisir un autre contenu.

## Programme (Tle complémentaires, `src/lib/server/programmes/transcriptions/T_COMP.md`)

Deuxième chapitre de l'année, juste après les suites. Public : élèves de Terminale qui n'ont PAS la spécialité.

- Disponible : tout le programme de 1re spé (second degré, dérivation des polynômes et quotients, sens de variation par le
  signe de la dérivée, exponentielle, somme des termes d'une suite géométrique) ; suites et limites de façon intuitive ;
  continuité **intuitive** (« la courbe se trace sans lever le crayon »), « une fonction dérivable sur un intervalle y est continue »
  (admis) ; théorème des valeurs intermédiaires (admis) et son cas strictement monotone ; tableau de variation et nombre de
  solutions de f(x) = k ; fonction réciproque d'une fonction continue strictement monotone, sa courbe ; balayage, dichotomie ; Python.
- **Pas vu, donc interdit** : raisonnement par récurrence (écrire « de proche en proche », ou admettre la formule générale),
  définition formelle d'une limite ou de la continuité, dérivée seconde, convexité, logarithme, intégrales.
- « Grands classiques » : rien d'autre que le disponible, variantes autonomes comprises.
- « Pour aller plus loin » : l'outil neuf est **entièrement** expliqué dans l'énoncé avant de servir (y compris dans la
  variante autonome). Un énoncé ne renvoie jamais à un autre exercice.

## Déjà en base, à ne pas refaire

« Algorithme de dichotomie » (x³ + x − 1), « Encadrement par balayage » (x³ + 3x − 5), « Rembourser un emprunt » (taux connu, on
cherche l'annuité), « La méthode de Newton » (x³ − 2), « Le volume de la boule, tranche par tranche » (ici on admet la formule).

## Écriture

- Consignes à l'infinitif. Anglais britannique scolaire dans `en/` et `sol-en/` (intermediate value theorem, continuous on,
  strictly increasing, bisection, inverse function, instalment, interest rate, secant).
- Deux ou trois phrases d'histoire ou de contexte au plus ; aucun fait historique incertain, aucune citation.
- `~…~` pour les calculs, `$…$` pour le reste (§ 4 de la démarche). Décimaux avec un POINT, dans les deux langues. Pas de crochets dans le texte brut (intervalle : `$[0\,;1]$`). Pas de
  `\quad`, `\boxed`, `\phantom`, `\varphi`, `\varepsilon` (les deux dernières font échouer tout le PDF). Un produit de deux termes indicés s'écrit avec `\times` (`v_n u_n` collé casse le PDF). Dans un même exercice,
  une lettre n'a qu'un sens.
- Théorème des valeurs intermédiaires, dans tous les corrigés : fonction **continue** (dire pourquoi : dérivable) et **strictement
  monotone** sur l'intervalle, valeurs aux bornes, k compris entre elles, conclusion « une unique solution ».
- Listes : `1.` puis `   a. …` à la ligne ; affichage 1) a) ; renvois « question 2) b) ».
- Calcul de plus de ~35 caractères ou plus de 2 « = » : `align*` à une seule colonne d'alignement. Colonne étroite au PDF :
  couper les lignes longues.
- Python : bloc ` ```python `, lignes courtes ; dans le texte, identifiants entre backticks. Tout programme donné ou attendu
  est exécuté dans `assert_all.py`.
- Figure : bloc natif ` ```figure ` ou ` ```courbe ` (4 couleurs au plus, noms de la palette), seulement si le plan le dit.
  Une figure d'énoncé ne donne aucune réponse. Pas d'image externe.
- Corrigé complet : chaque étape justifiée, théorème nommé avec ses hypothèses vérifiées, conclusion en français. Commencer
  par une phrase qui dit l'idée. N'arrondir qu'à la fin ; distinguer `=` et `\approx`.

## Fichiers

`md/<CLÉ>-guided.md` pour tous ; `<CLÉ>-autonomous.md` seulement si le plan l'indique (A) : même problème, 2 à 4
questions ouvertes, corrigé propre. Mêmes noms dans `sol/`, `en/`, `sol-en/`. `plan.json` et `chapitre.json` sont déjà
écrits : ne pas les modifier.

## Vérifications obligatoires (avant de rendre)

1. `verif/assert_all.py` : une assertion par résultat des corrigés (Fraction, Decimal, math : sympy n'est pas installé), programmes exécutés compris.
   `/Users/david/Coding/js/ubumaths/scripts/fiches/.venv/bin/python -I <fichier>`.
2. `pnpm check:ubumark <dossier>` : 0 problème.
3. Rendre la liste des **écarts au plan** et toute erreur trouvée dans le plan.
