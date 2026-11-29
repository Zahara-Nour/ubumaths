---
title: Lot d'outils remarques-ecritures-exactes (n° 95)
date: 2026-11-29
status: outil 95 livré (#3416), migration des specs #3419 ouverte
---

# Lot `remarques-ecritures-exactes`

## Reprendre ici

_Mis à jour le 2026-11-29, après #3416 ; #3419 ouverte._

- **État** : outil 95 livré (#3416) ; #3419 (migration de contenu : 37 specs de 19 modèles
  publiés) ouverte, `pnpm pr:merger 3419` lancé · **Prochaine action** : après le merge de #3419,
  ligne 95 au § 4 « Livré », lot `fait (#3416, #3419, 2026-11-29)`, journal archivé ·
  **En attente de David** : pousser la migration de #3419 en prod avant le prochain `deploy:prod` ·
  **Pièges en cours** : aucun · **Worktree / branche** : `../ubumaths-wt-outil-95-specs`,
  `chore/outil-95-specs-publies`.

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

### Décisions de David (2026-11-29, « je te suis »)

Q1, Q2 et Q3 (a), comme recommandé. Choix de mise en œuvre de la session, à signaler :

- Q3 (a) = contrainte neuve `numberFirst` (« Écris le nombre devant : 2x plutôt que x × 2. »),
  placée avant `products` ; sans réglage propre, elle prend celui de `products` (15 modèles en
  base ont `products: off`) ;
- (−3√2)/2 : √ d'un nombre compte comme une lettre dans la notation des monômes (comme (−2x)/3) ;
  `\frac{-3}{4}` (nombres seuls) garde sa remarque d'avant ;
- `numberFirst` ne juge pas un calcul entre nombres (10 × 9 × 8, (5 + 3) × 2).

### Mesure sur les specs (34 696 specs, 3 030 modèles de la base locale)

49 specs changent de remarque, une seule de statut : `3n+4\times\frac{…}{…}` perfectible →
juste (Q2). Les autres : `products` → `numberFirst` (`y*3`, `(y+6)*7`, `\pi\times12`), et
`reducedFractions` retiré de `\frac{9\times6}{5\times5}`, `\frac{4\times2}{3}x^3` (irréductibles,
`form` les juge). 22 modèles publiés concernés ; corpus `data/relecture` (8 fichiers) mis à jour.
`\frac{1}{2}\sqrt{2}x^2` a maintenant la forme de `\frac{\sqrt{2}}{2}x^2` (oracle des primitives).

### Revue Opus (2026-11-29)

Corrigés : `\frac{-3\times\sqrt{2}}{2}` recevait encore `reducedFractions` ; `2\sqrt{3}\times5`,
`2x\times3` recevaient « écris le nombre devant » (calcul à faire : `products` comme avant) ;
l'éditeur affichait « Défaut (warn) » pour `numberFirst` (maintenant « comme Symbole de
multiplication »). À dire à David : ½√3, 3/2 √2, −½√3 passent de mauvaise forme à juste pour √3/2
(√ d'un nombre rangée comme une lettre, comme ½x = x/2) ; `\cos(x)\times2`, `\sqrt{x}\times2`
reçoivent `numberFirst` ; `\frac{3\times2}{5}` n'a plus de remarque de fraction (fausse : 6/5 est
irréductible), `form` la juge toujours.

## Historique

- 2026-11-29 : #3419 ouverte (migration de contenu) : specs de la prod rejouées avant et après
  #3416, 37 specs de 19 modèles publiés changent de remarque (22 comptés sur la base locale),
  une seule de statut (`3n+4\times\frac{…}`, juste). Lot clos.

- 2026-11-29 : #3416 mergée. David : (A) ½√3 juste pour √3/2, gardé ; (B) migration des specs
  des modèles publiés, oui.

- 2026-11-29 : outil 95 codé et commité (f0a844a20f).

- 2026-11-29 : lot réservé par `pnpm outils lancer` (5b3981110b), worktree ouvert, constat mesuré.
