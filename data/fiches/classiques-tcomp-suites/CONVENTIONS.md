# Conventions — grands classiques de « Suites », Terminale mathématiques complémentaires (T_COMP)

Démarche et pièges : `docs/pratiques/fiches-exercices.md` (§ 2.3, § 3, § 4, § 5 : à lire). Syntaxe ubumark :
`docs/systeme/ubumark.md` (bloc ` ```courbe ` vers la ligne 1069, option `escalier` d'une suite récurrente ; exemples :
`data/fiches/classiques-1spe-suites/plus-loin/sol/P07-guided.md`, `data/fiches/classiques-tspe-continuite/classiques/md/C03-guided.md`).
Disposition et style à imiter : `data/fiches/classiques-tspe-recurrence-limites/` (md, sol, en, sol-en, generic.txt,
verif/assert_all.py). Les mathématiques sont fixées par `PLAN-EXERCICES.md` : rédiger, ne pas choisir un autre contenu.

## Programme (`src/lib/server/programmes/transcriptions/T_COMP.md`, « Suites numériques, modèles discrets »)

Les élèves ont suivi la spécialité en 1re et l'ont arrêtée : futurs étudiants en médecine, biologie, économie, sciences sociales.

- Disponible : tout le programme de 1re spé (suites arithmétiques et géométriques, sommes, variations, second degré, dérivation,
  exponentielle, probabilités conditionnelles et formule des probabilités totales) ; limite d'une suite, approche **intuitive** ;
  opérations sur les limites ; gendarmes ; limite de qⁿ pour q **positif** ; limite de 1 + q + … + qⁿ pour 0 < q < 1 ; suites
  arithmético-géométriques (suite constante solution, puis suite auxiliaire) ; représentation en escalier et conjecture ;
  Python (termes successifs, seuils, listes).
- **Interdit dans « Grands classiques »** : raisonnement par récurrence (il n'est pas au programme), définition formelle de la
  limite, théorème de convergence monotone, logarithme (chapitre suivant : un seuil se trouve par un programme ou par essais),
  matrices, limite de qⁿ avec q négatif citée comme un résultat de cours (passer par les gendarmes, comme le plan le dit).
- « Grands classiques » : un élève de ce niveau doit pouvoir tout faire seul, variantes autonomes comprises.
- « Pour aller plus loin » : l'outil neuf est **entièrement** expliqué dans l'énoncé avant de servir, variante autonome comprise.
  Un énoncé ne renvoie jamais à un autre exercice.

## Déjà en base, à ne pas refaire

« Proies et prédateurs » (Tle spé, équations différentielles de Lotka-Volterra, pêche dans l'Adriatique) : ne reprendre ni
l'Adriatique, ni l'effet de la pêche, ni les moyennes. « Une ville qui s'agrandit », « Rembourser un emprunt », « Une population
freinée selon le modèle de Verhulst ».

## Écriture

- Consignes à l'infinitif. Anglais britannique scolaire dans `en/` et `sol-en/`.
- Deux ou trois phrases d'histoire ou de contexte au plus ; aucun fait historique incertain, aucune citation. Les nombres d'un
  modèle inventé sont annoncés comme un modèle, pas comme des données réelles.
- `~…~` pour les calculs, `$…$` pour le reste (§ 4 de la démarche). Limites : `$\lim\limits_{n \to +\infty} u_n = 0$`.
  Décimaux avec un POINT, dans les deux langues. Pas de crochets dans le texte brut. Pas de `\quad`, `\boxed`, `\phantom`,
  `\varphi`, `\varepsilon`. Un produit de deux termes indicés s'écrit avec `\times` (`u_n v_n` collé casse le PDF). Ne pas
  nommer une grandeur `e` (nombre d'Euler). Dans un même exercice, une lettre n'a qu'un sens.
- Pourcentages dans une formule : écrire 0.08, pas 8 %.
- Listes : `1.` puis `   a. …` à la ligne ; affichage 1) a) ; renvois « question 2) b) ».
- Calcul de plus de ~35 caractères ou plus de 2 « = » : `align*` à une seule colonne d'alignement. Colonne étroite au PDF.
- Python : bloc ` ```python `, lignes courtes ; dans le texte, identifiants entre backticks. Tout programme donné ou attendu est
  exécuté dans `assert_all.py`.
- Figure : bloc natif ` ```courbe ` ou ` ```figure ` (4 couleurs au plus, noms de la palette). Une figure d'énoncé ne donne
  aucune réponse. Pas d'image externe.
- Corrigé complet : commencer par une phrase qui dit l'idée, justifier chaque étape, conclure en français dans le contexte.
  N'arrondir qu'à la fin ; distinguer `=` et `\approx`.

## Fichiers

`md/<CLÉ>-guided.md` et `<CLÉ>-autonomous.md` pour les exercices marqués (A) : même problème, 2 à 4 questions ouvertes, corrigé
propre. Mêmes noms dans `sol/`, `en/`, `sol-en/`. `plan.json` et `chapitre.json` sont déjà écrits : ne pas les modifier.

## Vérifications obligatoires (avant de rendre)

1. `verif/assert_all.py` : une assertion par résultat des corrigés (`Fraction`, pas de sympy), programmes exécutés compris.
   `/Users/david/Coding/js/ubumaths/scripts/fiches/.venv/bin/python -I <fichier>`.
2. `pnpm check:ubumark <dossier>` : 0 problème.
3. Rendre la liste des **écarts au plan** et toute erreur trouvée dans le plan.
