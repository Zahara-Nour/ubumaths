# Conventions — grands classiques de « Récurrence et limites de suites », Terminale spécialité (T_SPE)

Démarche et pièges : `docs/pratiques/fiches-exercices.md` (§ 2.3, § 3, § 4, § 5 : à lire).
Syntaxe ubumark : `docs/systeme/ubumark.md` ; langage des figures : `docs/systeme/geometrie/dsl-builtins.md`.
Disposition et style à imiter : `data/fiches/classiques-1spe-suites/` et `data/fiches/classiques-1spe-produit-scalaire/`
(md, sol, en, sol-en, generic.txt, verif/assert_all.py). Les mathématiques sont fixées par `PLAN-EXERCICES.md` :
rédiger, ne pas choisir un autre contenu.

## Programme (Tle spé, `src/lib/server/programmes/transcriptions/T_SPE.md`, « Suites », lignes 351 à 383)

C'est le **premier chapitre de l'année**.

- Disponible : tout le programme de 1re spé (suites arithmétiques et géométriques, sommes, variations, second degré,
  dérivation, exponentielle, sinus et cosinus d'un réel) ; raisonnement par récurrence ; définitions des limites (« tout
  intervalle ouvert contenant ℓ contient tous les termes à partir d'un certain rang ») ; opérations sur les limites ;
  comparaison, gendarmes ; limite de qⁿ ; toute suite croissante majorée (décroissante minorée) converge ; passage à la
  limite dans une inégalité large ; (u_n) et (u_{n+1}) ont la même limite ; valeur absolue ; Python (listes, seuils).
- **Pas encore vu** : continuité et théorème du point fixe (« ℓ = f(ℓ) car f est continue » est interdit : passer par les
  opérations sur les limites), limites de fonctions, logarithme (un seuil se trouve par un programme), intégrales,
  dénombrement (la factorielle s'explique), formules d'addition et de duplication.
- « Grands classiques » : rien d'autre que le disponible. Un élève de Terminale doit pouvoir tout faire seul, variantes
  autonomes comprises.
- « Pour aller plus loin » : l'outil neuf est **entièrement** expliqué dans l'énoncé avant de servir (y compris dans une
  variante autonome). Aucune connaissance du supérieur supposée. Un énoncé ne renvoie jamais à un autre exercice.

## Déjà en base, à ne pas refaire

« Une première récurrence » (principe, 1 + 3 + … , 10ⁿ + 1 divisible par 9 : ne pas reprendre cet exemple), « La méthode de
Héron », « La série harmonique », « Archimède encadre π », « La formule de Binet », « Les lapins de Fibonacci »,
« Récurrences linéaires d'ordre 2 », « Deux suites pour approcher √2 », « La suite k u(1 − u) pour deux valeurs de k »
(bac : deux convergences démontrées, ne pas les refaire), « Une population freinée selon le modèle de Verhulst ». Écrits en
1re spé : le nombre e comme somme des inverses des factorielles, et son irrationalité. Réservés à d'autres chapitres : point
fixe d'une fonction continue, dichotomie, constante d'Euler, série harmonique et logarithme.

## Écriture

- Consignes à l'infinitif. Anglais britannique scolaire dans `en/` et `sol-en/` (proof by induction, base case, inductive
  step, increasing and bounded above, squeeze theorem).
- Deux ou trois phrases d'histoire ou de contexte au plus ; aucun fait historique incertain, aucune citation.
- `~…~` pour les calculs, `$…$` pour le reste (§ 4 de la démarche). Limites : `$\lim\limits_{n \to +\infty} u_n = 0$`.
  Décimaux avec un POINT, dans les deux langues. Pas de crochets dans le texte brut (intervalle : `$[0\,;1]$`). Pas de
  `\quad`, `\boxed`, `\phantom`, `\varphi` (le nombre d'or s'écrit `$\Phi$` ou `~\phi~` : vérifier le rendu, garder une seule
  forme). Un produit de deux termes indicés s'écrit avec `\times` (`v_n u_n` collé casse le PDF). Dans un même exercice,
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

1. `verif/assert_all.py` : une assertion par résultat des corrigés (sympy, Fraction), programmes exécutés compris.
   `/Users/david/Coding/js/ubumaths/scripts/fiches/.venv/bin/python -I <fichier>`.
2. `pnpm check:ubumark <dossier>` : 0 problème.
3. Rendre la liste des **écarts au plan** et toute erreur trouvée dans le plan.
