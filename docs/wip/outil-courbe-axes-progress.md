---
title: Lot d'outils courbe-axes (115, puis 116)
date: 2026-12-02
status: phase 0 de 115 et 116 posée à David, en attente
---

# Lot `courbe-axes` — outils 115 et 116

## Reprendre ici

_Mis à jour le 2026-12-02, ouverture du lot._

- **État** : lot réservé, worktree ouvert ; phase 0 de 115 (second axe vertical) et 116 (nombres des abscisses en bas du cadre) envoyée à David · **Prochaine action** : sa réponse, puis tests rouges de 115 · **En attente de David** : réponses aux questions Q1 à Q4 ci-dessous · **Pièges en cours** : `données:` n'accepte qu'une série aujourd'hui (`CourbeData` unique) ; lot `barres-empilees` en cours sur `stat-chart` : n'y rien toucher · **Worktree / branche** : `../ubumaths-wt-outil-courbe-axes`, `feat/outil-courbe-axes`

## Phase 0 — proposition (2026-12-02)

### 115 — second axe vertical (S01-12, points 5-096 et 5-143)

Proposé : seulement dans ` ```courbe `, mode `données:` (pas dans les blocs statistiques).

```courbe
x: 2016 ; 2024
y: 0 ; 50
droite: 0 ; 1000
grille: 1 ; 10
axes: x = Année ; y = Abonnés (milliers) ; droite = Recettes (k€)
données: (2016 ; 12) ; (2018 ; 20) ; (2020 ; 31) ; (2022 ; 38) ; (2024 ; 45)   bleu   nom=Abonnés
données droite: (2016 ; 900) ; (2018 ; 700) ; (2020 ; 640) ; (2022 ; 500) ; (2024 ; 420)   rouge   nom=Recettes
```

- Nominal : l'axe de gauche gradué de 0 à 50 (pas 10), celui de droite de 0 à 1 000 ; les
  graduations de droite tombent sur les mêmes lignes de grille (5 intervalles des deux côtés,
  1 000 / 5 = 200). Chaque axe prend la couleur de sa série, son titre en haut.
- Limite : une seule série, sans `droite:` → rien ne change (bloc d'aujourd'hui).
- Erreur : `droite: 0 ; 1000` avec une grille de 7 intervalles (pas de 142,857…) → « Ligne N :
  les graduations de droite ne tombent pas sur des nombres simples : choisis une fenêtre droite
  divisible par 7 ». `données droite:` sans `droite:` → refusé. Deux séries de la même couleur →
  refusé.

Questions : Q1 courbe seule (pas les blocs stats) ? Q2 graduations de droite alignées sur la
grille de gauche ? Q3 mots `droite:` / `données droite:` ?

### 116 — nombres des abscisses en bas du cadre (2-367)

Réglage proposé, sur la ligne `axes:` : `axes: x = Année en bas`. L'axe reste tracé à y = 0,
mais les années s'écrivent sous le cadre. Q4 : mot `en bas` sur `axes:`, ou automatique dès
qu'une courbe de données passe sous 0 ?
