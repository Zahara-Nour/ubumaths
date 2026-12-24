# Conventions — grands classiques de « Suites », 1re spécialité (1_SPE)

Démarche et pièges : `docs/pratiques/fiches-exercices.md` (§ 2.3, § 3, § 4, § 5 : à lire).
Syntaxe ubumark : `docs/systeme/ubumark.md` (bloc ` ```figure ` compris). Disposition et style à imiter :
`data/fiches/continuite-tspe/applications/` (md, sol, en, sol-en, plan.json, generic.txt, verif/assert_all.py).
Les mathématiques sont fixées par `PLAN-EXERCICES.md` : rédiger, ne pas choisir un autre contenu.

## Programme (1re spé, `src/lib/server/programmes/transcriptions/1_SPE.md`, lignes 196 à 270)

- Disponible : suites explicites, par récurrence, par motif ; suites arithmétiques et géométriques (terme
  général, somme, sens de variation) ; 1 + 2 + … + n ; 1 + q + … + qⁿ ; suite auxiliaire GUIDÉE ; seuils par
  calculatrice ou Python ; listes Python ; second degré ; dérivation.
- Limite : intuitive seulement. Écrire « semble se rapprocher de », « devient aussi grand qu'on veut ».
  Jamais `\lim`, jamais « converge » dans la fiche « Grands classiques ».
- **Interdit dans « Grands classiques »** : raisonnement par récurrence, logarithme (un seuil se trouve par
  essais ou par un programme), limite formelle. Une preuve « de proche en proche » par télescopage est permise.
- Fiche « Pour aller plus loin » : l'outil neuf est toujours expliqué dans l'énoncé avant de servir. L'élève
  est en 1re : aucune connaissance de Terminale supposée, pas de logarithme.

## Déjà en base, à ne pas refaire

« La légende de l'échiquier », « Balle qui rebondit », « Pyramide de gobelets » (1 + 2 + … + n),
« Approcher π comme Archimède » (1re, trigonométrie : polygones inscrits, formule de doublement avec racines),
« Des rectangles d'aire 11 et la méthode de Héron » (bac).

## Écriture

- Consignes à l'infinitif. Anglais britannique scolaire dans `en/` et `sol-en/`.
- Deux ou trois phrases d'histoire ou de contexte au plus ; aucun fait historique incertain, aucune citation.
- `~…~` pour les calculs, `$…$` pour le reste (§ 4 de la démarche). Décimaux avec un POINT, dans les deux
  langues. Pas de crochets dans le texte brut. Pas de `\quad`. Pas de `\boxed`.
- Listes : `1.` puis `   a. …` à la ligne ; affichage 1) a) ; renvois « question 2) b) ».
- Calcul de plus de ~35 caractères ou plus de 2 « = » : `align*`.
- Python : bloc ` ```python ` ; dans le texte, identifiants entre backticks. Tout programme donné ou attendu est
  exécuté dans `assert_all.py`.
- Figure : bloc natif ` ```figure ` si possible (4 couleurs au plus, noms de la palette). Une figure d'énoncé ne donne
  aucune réponse. Pas d'image externe.
- Corrigé complet : chaque étape justifiée, chaque « de proche en proche » écrit, conclusion en français.

## Fichiers

`md/<CLÉ>-guided.md` pour tous ; `<CLÉ>-autonomous.md` seulement si le plan l'indique (même problème, 2 à 4
questions ouvertes, corrigé propre). Mêmes noms dans `sol/`, `en/`, `sol-en/`.
`plan.json` et `chapitre.json` : format de `scripts/classiques/plan.ts` (nœuds, thèmes, points ou note).

## Vérifications obligatoires (avant de rendre)

1. `verif/assert_all.py` : une assertion par résultat des corrigés (sympy, Fraction), programmes exécutés compris.
2. `pnpm check:ubumark <dossier>` : 0 problème.
3. Rendre la liste des **écarts au plan** et toute erreur trouvée dans le plan.
