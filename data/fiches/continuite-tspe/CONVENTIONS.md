# Conventions — fiches « Continuité », Terminale spécialité (T_SPE)

Démarche et pièges : `docs/pratiques/fiches-exercices.md` (§ 2.3, § 3, § 4, § 5 : à lire en entier).
Syntaxe ubumark : `docs/systeme/ubumark.md`. Modèle de disposition le plus récent :
`data/fiches/fonctions-affines-2nde/` (technique/ et applications/ : `plan.json`, `md/`, `sol/`,
`en/`, `sol-en/`, `generic.txt`, `verif/assert_all.py`). L'imiter (format des fichiers, style des
corrigés, `plan.json`), pas son contenu.

## Programme (Tle spé, § 4.4 de `docs/archive/programmes-de-suivi/terminale-spe-programme.md`, archivé le 2026-12-20)

- Au programme : continuité en un point (définition par les limites), sur un intervalle ; dérivable
  ⇒ continue ; image d'une suite convergente par une fonction continue ; théorème des valeurs
  intermédiaires (TVI) ; cas des fonctions continues strictement monotones ; solutions de f(x) = k
  (existence, unicité, encadrement) ; suites u(n+1) = f(u(n)) avec f continue d'un intervalle dans
  lui-même.
- Approfondissements (à signaler « Pour aller plus loin » dans le titre de section ou l'énoncé) :
  dichotomie, prolongement par continuité.
- **Hors programme** : justifier la continuité d'une fonction sur un intervalle (on l'**admet** ou
  on la **donne** : « on admet que f est continue sur … » ; polynômes, exponentielle, racine carrée,
  quotients sont continus sur leur ensemble de définition, cela se dit sans démonstration) ;
  réciproque d'une fonction continue (sauf exponentielle) ; logarithme (chapitre suivant : ne pas
  l'utiliser) ; trigonométrie de terminale non nécessaire.
- Limites de Tle disponibles : limites usuelles, opérations, croissances comparées (x·eˣ → 0 en −∞).
  Pas de section de rappels sur les limites (décision de David).
- Le théorème des valeurs intermédiaires s'énonce : « Si f est continue sur [a ; b], pour tout réel
  k compris entre f(a) et f(b), l'équation f(x) = k admet au moins une solution dans [a ; b]. »
  Corollaire (« théorème de la bijection » au sens scolaire, mais **ne pas employer le mot
  bijection**) : « continue et strictement monotone sur [a ; b] → exactement une solution ».
  Rédaction type attendue dans les corrigés : les trois hypothèses citées (continue, strictement
  monotone, k compris entre les images ou les limites), puis la conclusion.

## Rangement (pour le script, pas dans les fichiers)

Chaque exercice a un champ `subnotion` dans `plan.json` : `continuite-point`,
`valeurs-intermediaires`, `encadrement` ou `null` (notion Continuité seule).

## Écriture

- Français, vouvoiement impersonnel des consignes (« Déterminer… », « Justifier… »), comme les
  fiches existantes. Anglais britannique scolaire pour `en/` et `sol-en/` ; titres d'exercices
  traduits seulement dans `plan.json` (`en_title`).
- Notation : § 4 du document de démarche. `~…~` pour les calculs, `$…$` pour intervalles,
  ensembles, limites écrites en LaTeX (`$\lim\limits_{x\to 1^-} f(x)$` : vérifier le rendu ; à
  défaut `$\displaystyle\lim_{x \to 1,\ x<1} f(x)$`). Décimaux avec un point. Pas de `[` `]` dans
  le texte brut. Intervalles : `$[0\,;1]$`, `$]-\infty\,;0]$`.
- Listes : `1.` seul puis `   a. …` ; numérotation affichée 1) a) i) ; renvois « question 2) b) ».
- Calcul de plus de ~35 caractères ou plus de 2 « = » : `align*`.
- Tableau de variations : bloc ` ```variation ` (voir ubumark.md, tests
  `variation-table-*.test.ts`). Courbes : bloc ` ```courbe ` (lire `courbe-parser.ts` : fonction
  définie sur un intervalle, points marqués, segments ; ⚠️ `sur [a ; b]` met des points aux bouts :
  utile pour un saut — point plein = valeur prise, point creux = valeur non prise : vérifier que le
  bloc sait faire un point creux ; sinon illustration SVG → PNG 1 200 px dans `images/`, cf. § 4).
- Python : bloc ` ```python `, identifiants entre backticks dans le texte.
- Une image ou une courbe d'énoncé ne donne aucune réponse ; celle qui donne une réponse va au corrigé.

## Vérifications obligatoires (avant de rendre)

1. `verif/assert_all.py` : une assertion par résultat des corrigés (sympy ou Fraction ; encadrements
   vérifiés par le signe aux bornes, valeurs décimales arrondies vérifiées). Python :
   `python3 -m venv scripts/fiches/.venv && scripts/fiches/.venv/bin/pip install sympy pymupdf`
   (dans le worktree) puis `scripts/fiches/.venv/bin/python -I <dossier>/verif/assert_all.py`.
2. `pnpm check:ubumark <dossier>` : 0 problème.
3. Rendre la liste des **écarts au plan** (toute valeur changée, toute question réécrite) et pourquoi.
