---
title: Lot d'outils ecritures-exactes (n° 62, puis 77)
date: 2026-11-29
status: outil 62 codé, revue puis PR
---

# Lot `ecritures-exactes`

## Reprendre ici

_Mis à jour le 2026-11-29, avant la première PR._

- **État** : outil 62 codé (`exactReduced`, `questions/exact-reduced-form.ts`), tests verts, option vue
  dans l'éditeur · **Prochaine action** : PR → merge → outil 77 ·
  **En attente de David** : 10⁻³ juste ou refusé (refusé aujourd'hui) · **Pièges en cours** : `'reduite'` existe déjà (équation y = mx + p),
  d'où l'identifiant `exactReduced` · **Worktree / branche** : `../ubumaths-wt-outil-ecritures-exactes`,
  `feat/outil-ecritures-exactes`.

## Outil 62 — plusieurs écritures exactes justes

### Constat (2026-11-29, `checkForm` sans réglage, attendu π/2 − 1/2)

| Réponse         | Aujourd'hui            |
| --------------- | ---------------------- |
| π/2 − 1/2       | juste                  |
| −1/2 + π/2      | juste                  |
| (π − 1)/2       | mauvaise forme         |
| ½(π − 1)        | mauvaise forme         |
| π/2 − 0,5       | mauvaise forme         |
| π/2 − 2/4       | perfectible (fraction) |
| (2π − 2)/4      | mauvaise forme         |
| π/2 − 1/4 − 1/4 | mauvaise forme         |
| π/4 + π/4 − 1/2 | mauvaise forme         |

### Phase 0 proposée

Nouvelle forme exigée de la case, « toute écriture exacte réduite » (`requiredForm: 'reduced'`) ;
l'attendu ne sert plus de modèle de forme. Juste : même valeur et plus rien à calculer. Refusé avec
un message : fraction à réduire, calcul entre nombres non fait, termes semblables non regroupés,
racine à simplifier. Valeur approchée : fausse.

Questions à David : (1) π/2 − 0,5 juste ? (2) écriture non réduite : refusée ou perfectible ?
(3) nom de l'option dans l'éditeur.

### Réponse de David (2026-11-29)

« je te suis », en réponse aux trois questions et à mes recommandations : (1) π/2 − 0,5 juste ;
(2) écriture non réduite refusée, avec son message ; (3) libellé « Toute écriture exacte réduite ».

### Fait

- Forme exigée `exactReduced` : juge `analyzeExactReduced` (valeur exacte des morceaux lue par
  `exactRational`), messages « Réduis la fraction. », « Il reste un calcul à faire. », « Regroupe
  les termes semblables. », « Simplifie la racine. » ; branchée dans `judgeRequiredForm`, le schéma,
  l'éditeur (`form-options.ts`). 53 tests (`required-form-exact-reduced.test.ts`) ; preuve rouge :
  juge neutralisé → 27 échecs. Doc : `docs/systeme/questions.md` § `requiredForm`.
- Vu à l'écran (Playwright, admin local, port 5177) : option dans la liste « Forme requise » des
  champs partagés, puis affichée une fois choisie. Message de l'élève vu par les tests seulement
  (même rendu que le produit de facteurs premiers).
- Revue `code-reviewer` (Opus) : 1 bloquant (racine d'un entier de 40 chiffres → juge bloqué,
  recherche de facteur carré bornée à k ≤ 10⁴) et 4 corrigés (−5/3 refusé à tort ; π/2 × 2,
  π¹, π²/π, −(−π), π/(−2) acceptés à tort). Question laissée à David : 10⁻³, 2¹⁰, 3⁻¹ refusés
  (« calcul »).
- Remarque hors outil : (π − 1) × 0,5 est juste mais orange (« symboles de multiplication »), règle
  `products` existante.

## Historique

- 2026-11-29 : lot réservé par `pnpm outils lancer` (542f0780ea), worktree ouvert.
