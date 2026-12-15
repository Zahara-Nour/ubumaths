# Conventions — fiche « Fonction, dérivée, dérivée seconde : qui dit quoi ? », Terminale spécialité (T_SPE)

Démarche et pièges : `docs/pratiques/fiches-exercices.md` (§ 2.3, § 3, § 4, § 5 : à lire en entier).
Syntaxe ubumark : `docs/systeme/ubumark.md`. Modèle de disposition le plus récent :
`data/fiches/continuite-tspe/` (`plan.json`, `md/`, `sol/`, `en/`, `sol-en/`, `generic.txt`,
`verif/assert_all.py`). L'imiter (format des fichiers, style des corrigés), pas son contenu.

**Une seule fiche** (décision de David, 2026-12-16), dossier `fiche/`, 8 sections, 13 exercices,
fichiers `E01-guided.md` … `E13-guided.md` (variante `guided` seulement).

## Objectif de la fiche

Les élèves de Terminale confondent f, f′ et f″ : ils lisent « la courbe de f′ descend » comme
« f décroît », ou « f″ < 0 » comme « f décroît ». La fiche installe **une seule règle, répétée
partout** :

| Ce que je lis…                        | … me renseigne sur                          |
| ------------------------------------- | ------------------------------------------- |
| le **signe** de f′                    | les **variations** de f                     |
| les **variations** de f′ = signe de f″ | la **convexité** de f                       |
| un **changement de signe** de f′      | un **extremum** de f                        |
| un **extremum** de f′ = changement de signe de f″ | un **point d'inflexion** de f   |

Chaque corrigé **nomme l'étage** : « je lis le signe de f′, donc j'obtiens les variations de f »,
jamais une réponse sans cette phrase. Les corrigés rappellent le piège visé quand il y en a un.

## Programme (Tle spé, `src/lib/server/programmes/transcriptions/T_SPE.md` l. 411-438)

- Au programme : dérivée seconde ; fonction convexe (position courbe/sécantes ; équivalence
  **admise**, pour f deux fois dérivable, avec : courbe au-dessus de ses tangentes, f′ croissante,
  f″ ⩾ 0) ; point d'inflexion ; capacités : « lire sur une représentation graphique de f, de f′ ou
  de f″ les intervalles où f est convexe, concave, et les points d'inflexion » ; « esquisser
  l'allure de la courbe de f à partir de tableaux de variations de f, de f′ ou de f″ ».
- Définition de point d'inflexion à employer : point où la courbe **traverse sa tangente** ; pour
  f deux fois dérivable, c'est un point où f″ **s'annule en changeant de signe** (ou, ce qui
  revient au même, où f′ change de sens de variation).
- Hors de cette fiche : inégalités de convexité, logarithme (pas encore vu), dérivée n-ième.
- Les fonctions sont **données** ; aucun calcul de dérivée n'est demandé, sauf mention dans le
  plan (le but est de lire et d'interpréter). On peut **donner** les expressions dans le corrigé.

## Rangement (pour le script, pas dans les fichiers)

`plan.json` : champ `subnotion` de chaque exercice : `derivee-seconde` (« dérivée seconde »),
`inflexion` (« point d'inflexion ») ou `null` (notion « Convexité » seule).

## Écriture

- Français, consignes à l'infinitif (« Déterminer… », « Justifier… »), comme les fiches
  existantes. Anglais britannique scolaire pour `en/` et `sol-en/` ; titres traduits seulement dans
  `plan.json` (`en_title`).
- Notation : § 4 du document de démarche. `~…~` pour les calculs, `$…$` pour intervalles. Prime :
  `f'(x)`, `f''(x)` en syntaxe maison (vérifier le rendu ; f, g, h, u, v, w sont des fonctions par
  défaut ; toute autre lettre (d, v, N, C…) se déclare dans `generic.txt`). Décimaux avec un point.
  Intervalles : `$[0\,;1]$`, `$]-\infty\,;0]$`. Pas de `[` `]` dans le texte brut.
- Listes : `1.` seul puis `   a. …` ; numérotation affichée 1) a) i) ; renvois « question 2) b) ».
- Calcul de plus de ~35 caractères ou plus de 2 « = » : `align*`.
- **Courbes : bloc ` ```courbe `** (lire l'en-tête de `src/lib/ubumark/parser/courbe-parser.ts` et
  les tests `src/lib/ubumark/__tests__/courbe/`). Plusieurs fonctions dans un même repère, chacune
  nommée (`nom=C_1`), de couleurs différentes **et** de styles différents (plein / pointillé) pour
  une impression en noir et blanc. Vérifier que `exp(x)` (ou `e^x`) est lu par le bloc. ⚠️ `sur
  [a ; b]` met des points aux bouts : ne l'utiliser que si c'est voulu ; sinon laisser la fenêtre
  couper la courbe. Repère vide à compléter (esquisse) : bloc `courbe` sans fonction (cf. évaluation
  fonctions affines). Tout ce qu'on fait **lire** tombe sur un nœud de la grille (vérifié dans
  `assert_all.py`).
- Tableaux de variations / de signes : bloc ` ```variation ` (voir ubumark.md, tests
  `variation-table-*.test.ts`).
- Appariement (E10) : bloc ` ```associer ` avec des courbes comme éléments (ubumark.md § associer,
  `ASSOCIER_ITEM_BLOCKS`, PDF : courbe en taille `petite`). Si le bloc refuse, se rabattre sur deux
  séries de petites courbes numérotées 1 à 4 et A à D, et le signaler dans les écarts.
- Une courbe ou un tableau d'énoncé ne donne aucune réponse ; celle qui donne une réponse (esquisse
  attendue) va au corrigé.

## Vérifications obligatoires (avant de rendre)

1. `verif/assert_all.py` : une assertion par résultat des corrigés (sympy : dérivées données,
   zéros, signes, extremums, valeurs lues sur la grille, cohérence de chaque esquisse du corrigé avec
   ses tableaux). Python : `scripts/fiches/.venv/bin/python -I <dossier>/verif/assert_all.py` (venv
   déjà créé dans ce worktree, sympy installé).
2. `pnpm check:ubumark data/fiches/f-fprime-fseconde-tspe/fiche` : 0 problème.
3. Rendre la liste des **écarts au plan** (toute valeur changée, toute question réécrite) et pourquoi.
