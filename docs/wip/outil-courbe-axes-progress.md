---
title: Lot d'outils courbe-axes (115, puis 116)
date: 2026-12-02
status: 115 livré (#3596) ; 116 codé (automatique), PR à ouvrir
---

# Lot `courbe-axes` — outils 115 et 116

## Reprendre ici

_Mis à jour le 2026-12-02, 116 codé, PR à ouvrir._

- **État** : 115 livré (#3596) ; 116 (nombres des abscisses sous le cadre, automatique avec `données:`) codé sur `feat/outil-courbe-axes`, tests verts, vu à l'écran et au PDF · **Prochaine action** : PR, CI, merge ; après le merge, sur `main` : ligne `courbe-axes` d'`outils-lots.md` à « fait (#3596, #N) », n° de PR dans le § 4 d'`outils-manquants.md` (aujourd'hui « branche `feat/outil-courbe-axes` »), status du journal, puis versement (lot fini) · **En attente de David** : rien · **Pièges en cours** : lot `barres-empilees` sur `stat-chart` : n'y rien toucher · **Worktree / branche** : `../ubumaths-wt-outil-courbe-axes` / `feat/outil-courbe-axes`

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

### Q4 tranchée (2026-12-02)

Recommandation proposée puis « je te suis » de David : **automatique**, seulement pour les courbes de
données. Dès qu'un bloc a `données:` et que l'axe des abscisses n'est pas au bas du cadre, ses nombres
s'écrivent sous le cadre (l'axe reste tracé à y = 0). Les courbes de fonctions ne changent pas. Effet voulu
sur l'existant : les courbes de données publiées qui passent sous 0 (2-367) se corrigent sans retouche.

Revue de 115 (même réponse) : prose « Droite : … » non avalée (point-virgule exigé) ; PDF identique à
avant sans axe de droite ; graduation de droite en face de y = 0 gardée (vraie valeur, le « O » ne la
remplace qu'à gauche), doc précisée.

## 116 — fait (2026-12-02)

- Scène : `axes.xLabelsY` = bas du cadre quand le bloc a `données:` et que l'axe des abscisses n'y est pas
  (valeurs sous 0, ou toutes négatives : axe en haut), sinon l'axe. Les traits des graduations restent sur l'axe.
- Choix fait en codant : nombres sous le cadre → le 0 des abscisses garde son nombre (le « O » reste à
  l'origine, il ne remplace plus que le 0 des ordonnées).
- Écran (`Courbe.svelte`) et PDF (`courbe-typst.ts`) lisent `xLabelsY`. Test d'écran
  (`Courbe.svelte.test.ts`, « outil 116 ») vu rouge sans le correctif, vert avec. Vu : capture du banc de test
  navigateur et PDF du compilateur de la prod (températures de −10 à 20 : nombres 0…12 sous le cadre, axe à 0).
- Catalogue (`block-catalog/courbe.ts`) : une phrase de plus dans la description de `données:`, ni clé ni
  exemple neufs ; `utilitaires-et-demos.md` inchangée.
