---
title: Chantier outil-triangle-losange — outils 96 puis 106
date: 2026-11-29
status: phase 0 de l'outil 96 posée, en attente de David
---

# Chantier `outil-triangle-losange`

## Reprendre ici

_Mis à jour le 2026-11-29, ouverture du chantier._

- **État** : lot réservé ; outils 96 (triangle rectangle, hypoténuse donnée) puis 106 (losange). Les deux manquent bien dans le code (le parseur refuse `CAB = 90 ; BC = …` ; `ruled-polygon.ts` ne connaît que `carre` et `rectangle`).
- **Prochaine action** : réponse de David à la phase 0 du 96 (§ 1), puis tests rouges.
- **En attente de David** : Q1 à Q4 du § 1.
- **Pièges en cours** : même module que les autres lots de figure à compléter (`figure-composee-plus`, `construire-mesurer`, `codes-symetrique`) : `merge origin/main` avant la PR.
- **Worktree / branche** : `../ubumaths-wt-outil-triangle-losange` · `feat/outil-triangle-losange`.

## 1. Outil 96 — triangle rectangle dont l'hypoténuse est donnée (phase 0)

Programme : 6-173. Source : `docs/archive/wip/idees-6e-triangles/` (O1).

Aujourd'hui l'auteur écrit `triangle ABC : CAB = 90` (C n'importe où sur la perpendiculaire) ou
`CAB = 90 ; AC = 4 cm` (le côté de l'angle droit). Il ne peut pas donner `BC`, le côté opposé à
l'angle droit (l'hypoténuse) : le parseur refuse.

**Syntaxe proposée** : `verifier: triangle ABC : CAB = 90 ; BC = 7 cm` (papier uni, [AB] tracé).

**Ce que fait l'élève** : il trace à l'équerre la perpendiculaire à (AB) en A, ouvre son compas
à 7 cm sur la règle graduée, le pique en B, trace l'arc qui coupe la perpendiculaire en C, puis
trace [AC] et [BC]. Palette : Segment · Équerre · Compas · Règle graduée.

- **Nominal** : [AB] = 5 cm. Léa trace la perpendiculaire en A, ouvre le compas sur 7 cm, le
  pique en B, prend le croisement, trace [AC] et [BC] → juste. Le C de l'autre côté de (AB)
  est juste aussi.
- **Limite** : Léa trace [BC] avec la règle graduée seule, en tournant la règle autour de B
  jusqu'à toucher la perpendiculaire à 7 cm → refusé, « Ton sommet C est placé à l'œil :
  construis-le avec ton compas. » (le compas est l'outil de ce point du programme).
- **Erreur** : Léa ouvre le compas sur 6,5 cm → « Ton côté [BC] mesure 6,5 cm au lieu de 7 cm. » ;
  perpendiculaire tracée à l'œil → « Ton côté [AC] est tracé à l'œil : utilise l'équerre. »
  (messages qui existent déjà).
- **Erreur de l'auteur** : `BC` plus court que [AB] (ou égal) → refus à l'écriture : « l'hypoténuse
  [BC] doit être plus longue que [AB] ».

Questions :

- **Q1** : le compas seul (comme ci-dessus), ou la règle tournée autour de B acceptée aussi ?
  Recommandation : le compas seul.
- **Q2** : aussi `BC = u` (longueur reportée d'un segment de la figure, compas « Report », sans
  règle) ? Recommandation : oui, c'est le même juge.
- **Q3** : pas de version sur quadrillage (C ne tombe pas sur un nœud en général). D'accord ?
- **Q4** : C des deux côtés de (AB) juste, comme les autres triangles. D'accord ?
