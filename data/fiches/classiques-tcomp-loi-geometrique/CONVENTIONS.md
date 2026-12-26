# Conventions — grands classiques de « Loi géométrique », Terminale mathématiques complémentaires (T_COMP)

Démarche et pièges : `docs/pratiques/fiches-exercices.md` (§ 2.3, § 3, § 4, § 5 : à lire). Syntaxe ubumark : `docs/systeme/ubumark.md`
(blocs ` ```barres `, ` ```probtree `, ` ```python `). Disposition et style à imiter : `data/fiches/classiques-tcomp-suites/` (même niveau) et
`data/fiches/classiques-tspe-loi-binomiale/` (md, sol, en, sol-en, generic.txt, verif/assert_all.py). Les mathématiques sont fixées par
`PLAN-EXERCICES.md` : rédiger, ne pas choisir un autre contenu.

## Programme (`src/lib/server/programmes/transcriptions/T_COMP.md`, « Temps d'attente » et « Lois discrètes »)

Les élèves ont suivi la spécialité en 1re et l'ont arrêtée : futurs étudiants en médecine, biologie, économie, sciences sociales.

- Disponible : tout le programme de 1re spé (probabilités conditionnelles, probabilités totales, indépendance, variables aléatoires, espérance) ;
  loi binomiale ; loi géométrique sur 1, 2, 3, … : P(X = k) = (1 − p)^{k−1} p, P(X > k) = (1 − p)^k, espérance 1/p **admise**, absence de
  mémoire ; limites de suites (approche intuitive, opérations, gendarmes), limite de qⁿ et de 1 + q + … + qⁿ pour 0 < q < 1 ;
  logarithme (seuil avec ln qⁿ = n ln q), exponentielle ; Python.
- **Interdit dans « Grands classiques »** : variance de la loi géométrique, démonstration de E(X) = 1/p, raisonnement par récurrence, sommes infinies,
  notation Σ (écrire les sommes avec des points de suspension), lois à densité (chapitre suivant). L'espérance d'une somme de
  variables aléatoires est **rappelée dans l'énoncé** : « on admet que l'espérance d'une somme est la somme des espérances ».
- « Grands classiques » : un élève de ce niveau doit pouvoir tout faire seul, variantes autonomes comprises.
- « Pour aller plus loin » : l'outil neuf est **entièrement** expliqué dans l'énoncé avant de servir, variante autonome comprise.
  Un énoncé ne renvoie jamais à un autre exercice.

## Déjà en base, à ne pas refaire

« Le trousseau de clés », « Le centre d'appels », « Le ticket à gratter », « Le jeu du six », « La lampe de l'aquarium » (p = 0.01, plus de 30 jours,
seuil de 69 jours pour une chance sur deux), « Le 6 se fait attendre », « Démontrer l'absence de mémoire ». Réservés à d'autres lots : les naissances
d'Arbuthnot (loi binomiale), le paradoxe du bus et la demi-vie (lois à densité).

## Écriture

- Consignes à l'infinitif. Anglais britannique scolaire dans `en/` et `sol-en/` (geometric distribution, Bernoulli trial, first success, memoryless property,
  expected value, at least, at most, return period, heads, tails).
- Deux ou trois phrases d'histoire ou de contexte au plus ; aucun fait historique incertain, aucune citation. Un modèle est annoncé comme un modèle.
- `~…~` pour les calculs, `$…$` pour le reste (§ 4 de la démarche). Loi : « ~X~ suit la loi géométrique de paramètre ~p~ », puis
  `$\mathcal{G}(p)$` ; évènement : `$\{X > 4\}$` ; probabilité : `$P(X=3)$`, `$P(X\leqslant 5)$` ; conditionnelle : `$P_{X>3}(X>5)$`. Limites :
  `$\lim\limits_{n \to +\infty} q^n = 0$`. Décimaux avec un POINT, dans les deux langues. Pas de crochets dans le texte brut. Pas de `\quad`,
  `\boxed`, `\phantom`, `\varphi`, `\varepsilon`, `\lfloor`, `\sim`. Un produit de deux termes indicés s'écrit avec `\times`. Dans un même exercice, une
  lettre n'a qu'un sens. Variable aléatoire : jamais P, E ou V ; aucune grandeur nommée `e`.
- Loi géométrique justifiée à chaque fois : épreuve à deux issues, répétée de façon identique et indépendante, X rang du premier succès.
- Listes : `1.` puis `   a. …` à la ligne ; affichage 1) a) ; renvois « question 2) b) ». Jamais de paragraphe collé après une liste à puces.
- Calcul de plus de ~35 caractères ou plus de 2 « = » : `align*` à une seule colonne d'alignement. Colonne étroite au PDF : couper.
- Python : lignes courtes ; dans le texte, identifiants entre backticks. Tout programme donné ou attendu est exécuté dans `assert_all.py`.
- Figure : bloc natif seulement, 4 couleurs au plus (noms de la palette). Une figure d'énoncé ne donne aucune réponse. Pas d'image externe.
- Corrigé complet : commencer par une phrase qui dit l'idée, justifier chaque étape, conclure en français dans le contexte. N'arrondir qu'à la
  fin ; distinguer `=` et `\approx`. Probabilités arrondies à 10⁻⁴ sauf mention contraire (le dire dans l'énoncé).
- Version guidée : 6 questions au plus.

## Fichiers

`md/<CLÉ>-guided.md` et `<CLÉ>-autonomous.md` pour les exercices marqués (A) : même problème, 2 à 4 questions ouvertes, corrigé
propre. Mêmes noms dans `sol/`, `en/`, `sol-en/`. `plan.json` et `chapitre.json` sont déjà écrits : ne pas les modifier. `generic.txt` :
« CLÉ: f,g » ; déclarer une lettre annule la liste par défaut (f, g, h, u, v, w…) : les citer toutes. Vide sinon.

## Vérifications obligatoires (avant de rendre)

1. `verif/assert_all.py` : une assertion par résultat des corrigés (`Fraction`, `math`, pas de sympy), programmes exécutés compris (graine fixée pour les
   simulations). `/Users/david/Coding/js/ubumaths/scripts/fiches/.venv/bin/python -I <fichier>`.
2. `pnpm check:ubumark <dossier>` : 0 problème.
3. Rendre la liste des **écarts au plan** et toute erreur trouvée dans le plan.
