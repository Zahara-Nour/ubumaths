---
title: Lot d'outils resolution-lignes (outil 89)
date: 2026-12-01
status: phase 0 de l'outil 89 envoyée à David, en attente de sa réponse
---

# Lot `resolution-lignes` — outil 89

## Reprendre ici

_Mis à jour le 2026-12-01, à l'ouverture du lot._

- **État** : phase 0 de l'outil 89 écrite ci-dessous, envoyée à David · **Prochaine action** : coder
  dès sa réponse (tests rouges d'abord) · **En attente de David** : les 4 questions de la phase 0 ·
  **Pièges en cours** : « ou » n'est pas lu par le lecteur LaTeX (`x=1\text{ ou }x=-2` → null,
  `x=1 ou x=-2` → lu de travers) : couper la ligne sur « ou » avant de la lire · **Worktree /
  branche** : `../ubumaths-wt-outil-resolution-lignes`, `feat/outil-resolution-lignes`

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
