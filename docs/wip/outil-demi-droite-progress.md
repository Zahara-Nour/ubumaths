---
title: Chantier outil-demi-droite — outil n° 85
date: 2026-11-29
status: outil 85 codé, PR à ouvrir
---

# Chantier `outil-demi-droite`

## Reprendre ici

_Mis à jour le 2026-11-29, à l'ouverture de la PR de l'outil 85._

- **État** : outil 85 codé, `origin/main` intégré (outils 82 et 86), revue Opus faite et corrigée,
  rendu vérifié à l'écran, PR ouverte · **Prochaine action** : CI verte → merge, puis sur `main` :
  outil 85 « fait » dans `outils-lots.md`, retiré d'`outils-manquants.md` § 1 (versé en § 4),
  journal archivé · **En attente de David** : rien · **Pièges en cours** : aucun ·
  **Worktree / branche** : `../ubumaths-wt-outil-demi-droite`, `feat/outil-demi-droite`

## 1. Phase 0 — outil 85 (2026-11-29)

Source : `idees-6e-distances`, relevé 6G1 (exercice « tracer (AB), [AC], [CD) ; placer E ; placer F »),
CM2-095 (aucun modèle), CM2-088.

Ce qui manque aujourd'hui (vérifié dans le code) : `droite_par A ; B` ne se mêle pas à une figure
composée (`compositeFamilyOf` rend `null`) ; aucun outil ne trace une demi-droite (outils : droite,
segment, point, instruments) ; un point se juge à une place exacte (`point E = …`).

Exemple d'élève (quadrillage, points A, B, C, D donnés) :

```
outils: droite ; segment ; demidroite ; point
verifier: droite_par A ; B
verifier: segment [AC]
verifier: demidroite [CD)
verifier: point E = intersection(droite(A, B), demidroite(C, D))
verifier: point F sur (AB) hors de [AB]
```

- **Nominal** : l'élève trace (AB) à l'outil droite, [AC] à l'outil segment, [CD) à l'outil
  demi-droite (clic sur l'origine C, puis sur D ; le trait part de C, passe par D et file jusqu'au
  bord). Il place E au croisement, F sur (AB) au-delà de B → juste.
- **Limite** : F posé sur A ou sur B → faux (les bouts font partie du segment). [CD) tracée en
  cliquant C puis un autre nœud de la même demi-droite au-delà de D → juste (c'est la même).
- **Erreurs** (premier faux, « Étape n : … », comme toute figure composée) :
  - droite (CD) au lieu de [CD) : « Tu as tracé la droite (CD) : [CD) s'arrête en C, son origine. »
  - [DC) au lieu de [CD) : « Ta demi-droite part de D : [CD) part de C et passe par D. »
  - segment [CD] : « Tu as tracé le segment [CD] : la demi-droite [CD) continue après D. »
  - F hors de (AB) : « F n'est pas sur la droite (AB). »
  - F entre A et B : « F est sur le segment [AB] : place-le sur la droite (AB), mais pas entre A et B. »

Questions :

1. **Outil demi-droite** : un outil à part dans la palette (`demidroite`, deux clics : origine puis
   passage) — ma recommandation — ou un réglage de l'outil segment ?
2. **Syntaxe** : `demidroite [CD)` (comme `segment [AC]`), et `droite_par A ; B` gardé tel quel pour
   la droite, admis désormais dans une figure composée ?
3. **Point sous condition** : `point F sur <objet>` et, facultatif, `hors de <objet>` ; objets : droite
   `(AB)`, segment `[AB]`, demi-droite `[AB)`. Rien d'autre (pas de « à 3 cm de… ») dans cette PR ?
4. **Où** : point sous condition sur quadrillage seulement (touchers aux nœuds ; garde d'auteur : au
   moins un nœud de la fenêtre remplit la condition). L'outil demi-droite partout où l'outil droite
   existe (quadrillage et papier uni) ?
5. **Intersection avec une demi-droite** : `point E = intersection(droite(A, B), demidroite(C, D))`
   jugé comme les autres points (place exacte) ; si les deux ne se coupent pas, erreur d'auteur.
   D'accord ?

## Journal

- 2026-11-29 : lot réservé (par `pnpm outils lancer`), worktree prêt. Outil 85 vérifié manquant.
  Phase 0 posée.
- 2026-11-29 : David : « je suis tes recos » (les 5 questions tranchées comme recommandé).
- 2026-11-29 : codé. Décision dérivée : une figure composée faite seulement de `droite_par`,
  `segment [AC]`, `demidroite`, `point` et `point … sur` se prend sur quadrillage (l'exemple 6G1 est
  sur quadrillage ; le point sous condition l'exige) ; les autres restent sur papier uni. Une
  demi-droite seule est une figure composée d'une étape, sans « Étape 1 : ». `droite_par` mêlée à un
  carré coté donne désormais le message de la figure composée (test ajusté : une médiatrice).
- 2026-11-29 : `merge origin/main` (outils 82 « colorier » et 86 « codes ») : 12 fichiers en conflit,
  résolus en gardant les trois outils. Rendu vérifié à l'écran (Chromium, FlashCard) : palette,
  demi-droite jusqu'au bord, tout juste, (CD) à l'étape 3, F entre A et B à l'étape 5.
- 2026-11-29 : revue (`code-reviewer`, Opus) : aucune erreur de correction ; corrigé : sur
  quadrillage, points d'un trait droit dans la fenêtre et sur un nœud (`assertReachable`) ; `point F
sur …` refusé si F existe déjà ; F posé sur un point nommé = faux (« F est un nouveau point… »,
  comme la correction qui l'écarte) ; demi-droite hors figure composée = réponse forgée ;
  intersection avec une demi-droite nommée (`x = demidroite(C, D)`) gardée.
