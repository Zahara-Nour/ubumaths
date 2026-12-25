# Conventions — grands classiques de « Convexité », Terminale spécialité (T_SPE)

Démarche et pièges : `docs/pratiques/fiches-exercices.md` (§ 2.3, § 3, § 4, § 5 : à lire).
Syntaxe ubumark : `docs/systeme/ubumark.md` ; langage des figures : `docs/systeme/geometrie/dsl-builtins.md`.
Disposition et style à imiter : `data/fiches/classiques-tspe-recurrence-limites/` (md, sol, en, sol-en, generic.txt,
verif/assert_all.py) ; pour les blocs ` ```courbe `, `data/fiches/classiques-1spe-derivation/`. Les mathématiques sont fixées par
`PLAN-EXERCICES.md` : rédiger, ne pas choisir un autre contenu.

## Programme (Tle spé, `src/lib/server/programmes/transcriptions/T_SPE.md`, « Compléments sur la dérivation », lignes 409 à 438)

Quatrième chapitre de l'année, après récurrence et limites de suites, limites de fonctions, continuité.

- Disponible : tout le programme de 1re spé ; récurrence ; limites de suites et de fonctions ; continuité, théorème des valeurs
  intermédiaires (cas strictement monotone) ; composée et sa dérivée ; dérivée seconde ; fonction convexe (courbe sous ses
  sécantes, entre les deux points) ; pour une fonction deux fois dérivable, équivalence avec : courbe au-dessus de ses
  tangentes, f′ croissante, f″ positive ; concave de même ; point d'inflexion (la courbe traverse sa tangente, f″ s'annule en
  changeant de signe). Python (boucles, listes, seuils).
- **Pas encore vu** : logarithme (« prendre le ln » est interdit, énoncé et corrigé), dérivées de sinus et cosinus, primitives,
  intégrales, dénombrement (la factorielle s'explique), formules de Taylor, notation Σ (écrire les sommes avec des
  points de suspension), linéarité de l'espérance.
- « Grands classiques » : rien d'autre que le disponible. Un élève de Terminale doit pouvoir tout faire seul, variantes
  autonomes comprises.
- « Pour aller plus loin » : l'outil neuf est **entièrement** expliqué dans l'énoncé avant de servir (y compris dans une
  variante autonome). Aucune connaissance du supérieur supposée. Un énoncé ne renvoie jamais à un autre exercice.

## Déjà en base, à ne pas refaire

« La méthode de Newton » (1re spé : racine cubique de 2, tangentes, décroissance de la suite), « La méthode de Héron »,
« Au-dessus de ses tangentes », « Convexité de la fonction exponentielle » (milieu d'une corde), « L'inégalité de
Cauchy-Schwarz », « Le profil d'un toboggan et ses points d'inflexion » (bac), « Position, vitesse, accélération ». Réservés à
d'autres chapitres : courbe de Lorenz et utilité concave (Terminale complémentaires), limite de (1 + x/n)ⁿ (logarithme),
inégalité des moyennes pour deux nombres (2de), courbe de Gauss.

## Écriture

- Consignes à l'infinitif. Anglais britannique scolaire dans `en/` et `sol-en/` (convex, concave, chord, tangent line, point
  of inflection, second derivative, nth derivative, proof by induction, base case, inductive step).
- Deux ou trois phrases d'histoire ou de contexte au plus ; aucun fait historique incertain, aucune citation.
- `~…~` pour les calculs, `$…$` pour le reste (§ 4 de la démarche). Dérivée n-ième : `$f^{(n)}$`. Primes sur une
  autre lettre que f, g, h, u, v, w : `$…$`.
  Décimaux avec un POINT, dans les deux langues. Pas de crochets dans le texte brut (intervalle : `$[0\,;1]$`). Pas de
  `\quad`, `\boxed`, `\phantom`, `\varphi`, `\varepsilon` (ils font échouer tout le PDF). Un produit de deux termes indicés s'écrit avec `\times` (`v_n u_n` collé casse le PDF). Dans un même exercice,
  une lettre n'a qu'un sens.
- Récurrence, dans tous les corrigés : la propriété nommée et écrite, **initialisation**, **hérédité** (« soit n un entier
  tel que … »), **conclusion**.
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

1. `verif/assert_all.py` : une assertion par résultat des corrigés (`Fraction`, `Decimal`, `math` ; pas de sympy dans ce venv), programmes exécutés compris.
   `/Users/david/Coding/js/ubumaths/scripts/fiches/.venv/bin/python -I <fichier>`.
2. `pnpm check:ubumark <dossier>` : 0 problème.
3. Rendre la liste des **écarts au plan** et toute erreur trouvée dans le plan.
