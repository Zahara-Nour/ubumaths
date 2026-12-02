---
title: Lot d'outils courbe-axes (115, puis 116)
date: 2026-12-02
status: 115 codé (Q1 à Q3 validées le 2026-12-02), Q4 (116) ouverte
---

# Lot `courbe-axes` — outils 115 et 116

## Reprendre ici

_Mis à jour le 2026-12-02, 115 codé et commité, PR pas encore ouverte._

- **État** : 115 (second axe vertical) codé et commité sur la branche ; `check:incremental` 0 erreur ; revue `code-reviewer` faite (aucun bloquant) ; rendu vu à l'écran et au PDF · **Prochaine action**, dans l'ordre : (1) corriger `src/lib/ubumark/__tests__/generators/courbe-typst.test.ts` « titre de l'axe y : à gauche de l'axe quand il est au bord droit » : la regex attend `text(size: 7.5pt, "…")`, le titre y porte maintenant `fill: black` → l'ajuster (ou ne mettre `fill:` qu'avec un axe de droite) ; (2) revue n° 2 : `looksLikeCourbeLine` avale une ligne de prose « Droite : … » → exiger `;` dans la valeur de `droite:` ; (3) revue n° 3 : commentaire de `bottomExtra` déplacé par erreur au-dessus de `rightExtra` (`Courbe.svelte`) ; (4) revue n° 4 : graduation de droite en face de y = 0 affichée seule quand l'origine est visible → appliquer le même filtre qu'à gauche ou le dire dans la doc ; (5) `git merge origin/main`, `pnpm types:cliquet`, `pnpm test:server src/lib/ubumark`, test client `Courbe.svelte.test.ts` ; (6) PR (`Doc-inchangée` inutile : `docs/systeme/ubumark.md` à jour), `pnpm pr:merger <n>` ; (7) après merge : 115 au § 4 « Livré » d'`outils-manquants.md` · **En attente de David** : Q4 (116 : mot `en bas` sur `axes:`, ou automatique ?), pas tranchée · **Pièges en cours** : lot `barres-empilees` sur `stat-chart` : n'y rien toucher ; serveur de dev de ce worktree sur le port 5178 (l'arrêter par `lsof -ti tcp:5178`) ; captures dans `.captures/` (ignoré) · **Worktree / branche** : `../ubumaths-wt-outil-courbe-axes`, `feat/outil-courbe-axes`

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

### Réponse de David (2026-12-02)

« je te suis » : Q1, Q2, Q3 validées telles que proposées. Q4 n'avait pas de recommandation : **pas
tranchée**, à reposer avant de coder 116.

## 115 — fait (2026-12-02)

- Écart à l'exemple de la phase 0 : pas de `nom=` sur une ligne de données (le nom d'une courbe n'accepte que
  `C_f`, une lettre…) ; le titre de chaque axe, de la couleur de sa série, joue ce rôle. Seule une couleur se
  met après les points.
- Graduations de droite en face de celles de gauche (une sur `stride` au-delà de 12 comme à gauche) ;
  refus au-delà de deux décimales.
- Vu à l'écran (tailles moyenne et petite, capture du navigateur de test) et au PDF (compilateur de la
  prod, `scripts/fiches/compile-prod.mjs`) : au PDF, le 0 de droite était caché par la flèche de l'axe x,
  nombres décalés au-delà.
