---
title: Lot d'outils ecritures-exactes (n° 62, puis 77)
date: 2026-11-29
status: phase 0 du 62 posée, en attente de David
---

# Lot `ecritures-exactes`

## Reprendre ici

_Mis à jour le 2026-11-29, avant la première PR._

- **État** : outil 62 vérifié manquant ; phase 0 posée à David (ci-dessous) · **Prochaine action** :
  réponse de David → tests rouges → code (mathAST, agent `mathast-expert`) · **En attente de
  David** : les 3 questions de la phase 0 du 62 · **Pièges en cours** : aucun · **Worktree /
  branche** : `../ubumaths-wt-outil-ecritures-exactes`, `feat/outil-ecritures-exactes`.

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

## Historique

- 2026-11-29 : lot réservé par `pnpm outils lancer` (542f0780ea), worktree ouvert.
