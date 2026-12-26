# Conventions — grands classiques de « Primitives et équations différentielles », Terminale complémentaires (T_COMP)

Démarche et pièges : `docs/pratiques/fiches-exercices.md` (§ 2.3, § 3, § 4, § 5 : à lire).
Syntaxe ubumark : `docs/systeme/ubumark.md`. Disposition et style à imiter : `data/fiches/classiques-tcomp-convexite/classiques/`
(md, sol, en, sol-en, generic.txt, verif/assert_all.py, blocs ` ```courbe `). Les mathématiques sont fixées par
`PLAN-EXERCICES.md` : rédiger, ne pas choisir un autre contenu.

## Programme (`src/lib/server/programmes/transcriptions/T_COMP.md`, « Primitives et équations différentielles » lignes 442 à 467)

Cinquième chapitre de l'année, après suites, continuité, convexité et logarithme. Public : élèves qui n'ont pas gardé la
spécialité (économie, médecine, sciences sociales) : phrases simples, calculs courts, chaque nombre interprété. Aucune connaissance de
physique supposée : l'énoncé dit que la vitesse est la dérivée de la distance, l'accélération celle de la vitesse.

- Disponible : tout le programme de 1re spé ; limites de fonctions (approche intuitive), dérivées de x ↦ f(ax + b), e^u, ln u, u² ;
  logarithme népérien (équations, inéquations) ; suites géométriques et leur limite ; primitives des fonctions de
  référence et des formes 2uu′, e^u u′, u′/u ; deux primitives sur un intervalle diffèrent d'une constante ; y′ = ay ; y′ = ay + b par la
  solution constante ; méthode d'Euler sur des exemples (à expliquer en une phrase).
- **Pas encore vu** : intégrale, aire sous une courbe (interdits, énoncé et corrigé), lois à densité.
  Pas au programme : y′ = ay + f, composée générale, récurrence, équation du second ordre.
- Rien d'autre que le disponible : un élève doit pouvoir tout faire seul, variantes autonomes comprises.

## Déjà en base, à ne pas refaire

« La chute des corps » (2de : raisonnement sur les deux pierres attachées, règle des nombres impairs, tour de 57 m, Lune),
« Galilée et la bille : la vitesse à un instant donné » (1re), « La goutte de pluie et sa vitesse limite » (Tle spé : frottement de l'air),
« Le freinage d'un chariot de manège », « Charge d'un condensateur ». Un énoncé ne renvoie jamais à un autre exercice.

## Écriture

- Consignes à l'infinitif. Anglais britannique scolaire dans `en/` et `sol-en/` (antiderivative, differential equation, initial condition,
  depth, speed, acceleration, braking distance). Deux ou trois phrases de contexte au plus ; aucun autre fait historique que ceux du plan.
- `~…~` pour les calculs, `$…$` pour le reste (§ 4 de la démarche). Primes sur une autre lettre que f, g, h, u, v, w : `$…$`,
  ou lettre déclarée dans `generic.txt`. Décimaux avec un POINT, dans les deux langues. Pas de crochets dans le texte brut (intervalle :
  `$[0\,;1]$`). Pas de `\quad`, `\boxed`, `\phantom`, `\varphi`, `\varepsilon` (ils font échouer tout le PDF).
  Dans un même exercice, une lettre n'a qu'un sens. Variable aléatoire : jamais P, E ou V.
- Listes : `1.` puis `   a. …` à la ligne ; affichage 1) a) ; renvois « question 2) b) ».
- Calcul de plus de ~35 caractères ou plus de 2 « = » : `align*` à une seule colonne d'alignement ; couper les lignes longues.
- Tableaux markdown : formules des cellules en `$…$` ; 6 colonnes au plus.
- Figures : bloc natif ` ```courbe ` seulement là où le plan le dit (4 couleurs au plus, noms de la palette), avec une
  `description`. Une figure d'énoncé ne donne aucune réponse.
- Corrigé complet : commencer par une phrase qui dit l'idée ; théorème nommé, hypothèses vérifiées ; conclusion en français
  (que veut dire le nombre trouvé ?). N'arrondir qu'à la fin ; distinguer `=` et `\approx`.

## Fichiers

`md/<CLÉ>-guided.md` et `md/<CLÉ>-autonomous.md` (même problème, 3 à 5 questions ouvertes, corrigé propre). Mêmes noms dans
`sol/`, `en/`, `sol-en/`. `plan.json` et `chapitre.json` sont déjà écrits : ne pas les modifier.

## Vérifications obligatoires (avant de rendre)

1. `verif/assert_all.py` : une assertion par résultat des corrigés (`Fraction`, `Decimal`, `math` ; pas de sympy).
   `/Users/david/Coding/js/ubumaths/scripts/fiches/.venv/bin/python -I <fichier>`.
2. `pnpm check:ubumark <dossier>` : 0 problème.
3. Rendre la liste des **écarts au plan** et toute erreur trouvée dans le plan.
