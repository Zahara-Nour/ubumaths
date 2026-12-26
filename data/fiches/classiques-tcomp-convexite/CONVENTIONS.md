# Conventions — grands classiques de « Convexité », Terminale complémentaires (T_COMP)

Démarche et pièges : `docs/pratiques/fiches-exercices.md` (§ 2.3, § 3, § 4, § 5 : à lire).
Syntaxe ubumark : `docs/systeme/ubumark.md`. Disposition et style à imiter : `data/fiches/classiques-tspe-convexite/classiques/`
(md, sol, en, sol-en, generic.txt, verif/assert_all.py, blocs ` ```courbe `). Les mathématiques sont fixées par
`PLAN-EXERCICES.md` : rédiger, ne pas choisir un autre contenu.

## Programme (`src/lib/server/programmes/transcriptions/T_COMP.md`, « Fonctions convexes » lignes 469 à 481, thème « Répartition des richesses, inégalités » lignes 236 à 252)

Troisième chapitre de l'année, après les suites et « continuité et variations ». Public : élèves qui n'ont pas gardé la
spécialité (économie, médecine, sciences sociales) : phrases simples, calculs courts, chaque nombre interprété.

- Disponible : tout le programme de 1re spé (dérivées, exponentielle, second degré, variable aléatoire, espérance,
  événements indépendants) ; théorème des valeurs intermédiaires (cas strictement monotone) ; dérivées de x ↦ f(ax + b),
  e^u, u² ; dérivée seconde ; fonction convexe (courbe sous ses sécantes, entre les deux points) ; pour une fonction
  dérivable, équivalences admises avec : courbe au-dessus de ses tangentes, f′ croissante, f″ positive ; concave de même ;
  point d'inflexion.
- **Pas encore vu** : logarithme (interdit, énoncé et corrigé), primitives, intégrales, aire sous une courbe, loi binomiale.
  Pas au programme : composée générale, récurrence, inégalité de Jensen.
- Rien d'autre que le disponible : un élève doit pouvoir tout faire seul, variantes autonomes comprises.

## Déjà en base ou réservé, à ne pas refaire

« L'inégalité de Jensen », « Le paradoxe de Saint-Pétersbourg » (ne pas l'évoquer), « Contrat d'assurance » (1re, espérance seule),
« Convexité de la fonction exponentielle ». **L'indice de Gini est réservé au chapitre d'intégration : ne pas le nommer**, ni
parler d'aire. Un énoncé ne renvoie jamais à un autre exercice.

## Écriture

- Consignes à l'infinitif. Anglais britannique scolaire dans `en/` et `sol-en/` (convex, concave, chord, tangent line, expected
  value, standard of living, premium). Deux ou trois phrases de contexte au plus ; aucun autre fait historique que ceux du plan.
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
