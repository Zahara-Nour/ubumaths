---
title: Lot d'outils resolution-lignes (outil 89)
date: 2026-12-01
status: outil 89 codé, revue en cours, PR à ouvrir
---

# Lot `resolution-lignes` — outil 89

## Reprendre ici

_Mis à jour le 2026-12-01, outil 89 codé et revu, PR ouverte._

- **État** : phase 0 validée (David : « je te suis » = les 4 recommandations), outil 89 codé,
  tests verts, rendu vu · **Prochaine action** : `pnpm pr:merger` de la PR, puis
  outil 89 au § 4 « Livré » d'`outils-manquants.md` et clore le lot · **En attente de David** : rien · **Pièges en cours** : `solveInequality` sans
  repli numérique rend `partial` même pour `-2x ⩾ 6` (le laisser par défaut) ; après
  `insert('\text{ ou }')` le curseur restait en mode texte (corrigé : `switchMode math`) ·
  **Worktree / branche** : `../ubumaths-wt-outil-resolution-lignes`, `feat/outil-resolution-lignes`

## Le lot

Un seul outil : **89**, étendre la case « résolution » (outil 55, `answerKind: 'resolution'`,
`src/lib/questions/resolution/resolution-answer.ts`) aux **inéquations** (dernière ligne `x ⩽ k`) et
aux **produits nuls** (dernière ligne `x = a ou x = b`). Points 2-280 et 2-267 (Seconde). Source :
`docs/archive/wip/idees-2de-calcul-litteral/` (fiche O1, relevé 2L30-6 et 2L22-5). Lot mathAST
(règle 1).

## Sonde du 2026-12-01

- `x\le 3`, `x\leqslant 3`, `-2x\ge 6` : lus comme des relations `<=` / `>=`.
- `solveInequality(-2x+1 ⩾ 7)` rend `]−∞ ; −3]` (bornes exactes) : de quoi comparer deux lignes.
- `x=1\text{ ou }x=-2`, `x-1=0\text{ ou }x+2=0` : non lus ; `x=1 ou x=-2` : lu comme une seule
  égalité (o·u·x…), faux.

## Phase 0 — outil 89 (envoyée le 2026-12-01)

Rien ne change pour l'auteur : même case `answerKind: 'resolution'`, le champ `equation:` peut
porter une inéquation (`-2x+1\ge 7`) ou un produit (`(x-1)(x+2)=0`) ; réponse attendue
`x\le {{k}}` ou `x={{a}}\text{ ou }x={{b}}`.

**A. Inéquation** — énoncé : résoudre −2x + 1 ⩾ 7.

- Nominal : l'élève écrit `−2x ⩾ 6`, puis `x ⩽ −3` → juste. Chaque ligne doit avoir les mêmes
  solutions que la précédente, comme pour les équations.
- Erreur : il oublie de changer le sens, `x ⩾ −3` → faux, ligne 2 marquée.
- Limite : `x ⩽ −3` seul (sans étape) → juste, sauf si le modèle exige des lignes (`minLines`).
- Conclusion : doit être `x ⩽ …`, `x < …`, `x ⩾ …` ou `x > …`, x à gauche.

**B. Produit nul** — énoncé : résoudre (x − 1)(x + 2) = 0.

- Nominal : `x − 1 = 0 ou x + 2 = 0`, puis `x = 1 ou x = −2` → juste (dans n'importe quel ordre).
  Une ligne avec « ou » a pour solutions celles de ses morceaux réunies.
- Erreur : `x = 1` seul → faux (« il manque une solution » : la ligne n'a pas les mêmes solutions).
- Erreur : `x = 1 et x = −2` → faux, message « écris « ou » entre les solutions ».
- Chaque valeur finale est jugée pour son écriture (fraction à simplifier…), comme aujourd'hui.

**Questions à David**

1. Sens oublié : message précis (« Ligne 2 : en multipliant ou divisant par un nombre négatif, on
   change le sens ») plutôt que le message général « pas les mêmes solutions » ? Recommandé : oui.
2. Conclusion écrite à l'envers, `−3 ⩾ x` : refusée avec « écris x à gauche : x ⩽ … », ou acceptée ?
   Recommandé : refusée avec ce message.
3. Écrire « ou » : l'élève le tape au clavier dans la case ; faut-il aussi une touche « ou » sous la
   case résolution ? Recommandé : la touche, en plus du clavier.
4. Racine double, (x − 3)² = 0 : `x = 3` seul juste ; `x = 3 ou x = 3` juste aussi ? Recommandé :
   les deux justes.

Hors de l'outil : réponse en intervalle `S = ]−∞ ; −3]` (la case `S=` existe déjà), droite graduée
des solutions.

## Décision de David (2026-12-01)

« je te suis » : les 4 recommandations. Sens oublié → message précis ; `−3 ⩾ x` refusée (« Écris x
à gauche : x ⩽ … ») ; touche « ou » sous la case, en plus du clavier ; racine double : `x = 3` et
`x = 3 ou x = 3` justes.

## Fait (2026-12-01)

- `resolution-answer.ts` : ligne coupée sur « ou » (`\text{ ou }`, `\mathrm{ou}`, lettres `oux`),
  « et » → message ; ensembles `finite` / `all` / `region` (inéquation, `solveInequality`, domaines
  comparés par `difference` dans les deux sens) ; sens oublié détecté en retournant la ligne ;
  `finalValue` → `finalValues` ; `expectedResolutionValues`.
- `answer-validator.ts` : chaque valeur finale jugée contre la valeur attendue qui lui correspond.
- `ResolutionInput.svelte` : touche « ou » (dernière ligne touchée, curseur rendu aux maths).
- `/dev/carte-question?question=resolution_inequation` et `resolution_produit`.
- Tests : `resolution-inequation-produit.test.ts` (30), câblage (+11), écran (+2, preuve rouge de
  la touche « ou » sans le correctif vue).
- Vu à l'écran (Playwright, iPhone, compte admin local) : produit nul juste avec la touche « ou »,
  sens oublié (✓ puis ✗ et le message précis), inéquation juste ; 0 erreur de console.

## Revue `code-reviewer` (opus), 2026-12-01, corrigée

- Faux juste : valeur à simplifier en 2e position (`x = 1 ou x = -4/2`) notée 1 point → le pire
  verdict l'emporte (½).
- « Sens oublié » annoncé pour un sens changé à tort (`2x > 6` puis `x < 3`) → seulement quand la
  ligne garde le sens de la précédente, dans une région.
- Garde de complexité sur la ligne entière, 4 morceaux « ou » au plus.
- « écris une inéquation » dans une inéquation.
- Laissés, écrits dans la doc : valeurs répétées acceptées (`x = 2 ou x = 2`, l'affirmation est
  vraie) ; inéquation dont l'ensemble est un point, vide ou ℝ hors de portée (refusée à l'auteur).
