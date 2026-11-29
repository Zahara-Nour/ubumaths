---
title: Lot d'outils remarques-ecritures-exactes (n° 95)
date: 2026-11-29
status: phase 0 posée, en attente de David
---

# Lot `remarques-ecritures-exactes`

## Reprendre ici

_Mis à jour le 2026-11-29, phase 0._

- **État** : phase 0 de l'outil 95 posée (ci-dessous), rien codé · **Prochaine action** : réponse
  de David aux questions Q1-Q3, puis tests rouges dans `mathAST/superflu/__tests__/` · **En
  attente de David** : Q1, Q2, Q3 · **Pièges en cours** : les remarques jugent toutes les cases,
  avec ou sans forme : passer `pnpm question:specs` avant et après · **Worktree / branche** :
  `../ubumaths-wt-outil-remarques-ecritures-exactes`, `feat/outil-remarques-ecritures-exactes`.

## Outil 95 — remarques de présentation fausses

### Constat (2026-11-29, `cosmeticViolations` sans réglage)

| Réponse       | Remarque aujourd'hui | Cause                                                       |
| ------------- | -------------------- | ----------------------------------------------------------- |
| √2 × 3/2      | `products`           | le × devant une fraction est retiré : « √2 3/2 »            |
| 3 × √2/2      | `products`           | idem, « 3 √2/2 » se lit comme un nombre mixte               |
| 3 × 1/2       | `products`           | idem, « 3 ½ » est un nombre mixte : remarque fausse         |
| (3 × √2)/2    | `reducedFractions`   | la règle reconstruit la fraction même sans rien réduire     |
| (−3√2)/2      | `reducedFractions`   | idem (le signe passe devant la fraction) ; (−2x)/3 n'a rien |
| (2 × x)/3     | `reducedFractions`   | idem                                                        |
| (π − 1) × 0,5 | `products`           | × devant un nombre                                          |
| x × 2         | `products`           | × devant un nombre                                          |
| 6√2/4, 4x/6   | `reducedFractions`   | juste (la fraction se réduit)                               |

### Questions posées à David

- **Q1 (fraction)** : « La fraction peut être simplifiée » seulement quand elle se réduit vraiment
  (6√2/4, 4x/6). (−3√2)/2 n'a plus de remarque ; (3 × √2)/2 reçoit celle du × (« symboles de
  multiplication », vraie : 3√2/2).
- **Q2 (× devant une fraction)** : jamais signalé (√2 × 3/2, 3 × √2/2, 3 × 1/2, x × 3/2) ; 3/2 × x
  reste signalé (3/2 x se lit bien).
- **Q3 (× devant un nombre : x × 2, √2 × 3, (π − 1) × 0,5)** : (a) remarque gardée, message changé
  (« Écris le nombre devant : 3√2 ») — recommandé ; (b) plus de remarque ; (c) rien ne change.

## Historique

- 2026-11-29 : lot réservé par `pnpm outils lancer` (5b3981110b), worktree ouvert, constat mesuré.
