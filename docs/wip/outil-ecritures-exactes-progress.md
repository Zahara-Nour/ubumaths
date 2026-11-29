---
title: Lot d'outils ecritures-exactes (n° 62, puis 77)
date: 2026-11-29
status: outil 62 livré (#3352, #3355) ; outil 77 à faire
---

# Lot `ecritures-exactes`

## Reprendre ici

_Mis à jour le 2026-11-29, fiche c2-07-0 (PR ouverte, NON mergée)._

- **État** : outils 62 et 77 livrés (#3352, #3355, #3362, #3365) ; fiche c2-07-0 faite sur
  `feat/fiche-c2-07-sans-racine` : les 3 variations passent à `exactNoRadicalDenominator`
  (29 specs vertes), migration de contenu `20261129104607_questions_2de_nombres_c2_contenu`
  (modèle 96ede34c publié) · **En attente de David** : ⛔ un `deploy:prod` d'abord : la prod
  (0.118.0) n'a ni #3352 ni #3362 ; une forme inconnue y rend TOUTE réponse « mauvaise forme ».
  Ne pas merger la PR avant (le `db push` d'une autre session jouerait la migration) ·
  **Prochaine action** : après le déploiement, merger, `db:migrate`, série de relecture
  (`scripts/series/creer-serie.ts`), relecture par David dans `/dev/modeles` ; puis clore le lot
  dans `outils-lots.md` et verser le journal · **Pièges en cours** : `'reduite'` = équation
  y = mx + p, d'où `exactReduced` ; `√2 × 3/2` perfectible (remarque « produits » héritée,
  signalée, spec non écrite) · **Worktree / branche** : `ubumaths-wt-outil-ecritures-exactes`,
  `feat/fiche-c2-07-sans-racine`.

## Fiche c2-07-0 — rationaliser un dénominateur

- v0, v1 : motif `u/v:integer` (acceptable `u:rationalType*sqrt(w)`) remplacé par
  `exactNoRadicalDenominator` ; v2 (sans forme) équipée aussi. `3/2 × √2`, `1,5√2`, `5/6 × √3`,
  `−2 + √5` justes ; `6√2/4`, `√18/2`, `3√2/√4`, `10√3/12`, `(√5 − 2)/1`, `(2√5 − 4)/2`,
  `1/(√5 + 2)` mauvaise forme. Spec « perfectible : 3/2 × √2 » devenue juste.
- `question:specs` 29/29, 150 tirages ; `migrations-contenu-publie` vert (453 tests).
- Prod lue : `matchesPredefinedForm` de 0.118.0 n'a pas de `case` pour la forme → `undefined` →
  « violated » pour toute réponse. D'où le déploiement d'abord.

## Outil 77 — forme « sans racine au dénominateur »

### Constat (2026-11-29, modèle 96ede34c v0, attendue 3√2/2, motif `u/v:integer`)

| Réponse         | Aujourd'hui                      | `exactReduced` seul   |
| --------------- | -------------------------------- | --------------------- |
| 3√2/2           | juste                            | juste                 |
| 3/2 × √2, 1,5√2 | perfectible (« pas la forme »)   | juste                 |
| 3/√2            | mauvaise forme (message général) | **juste** (le manque) |
| 6√2/4           | perfectible (fraction)           | refusé (fraction)     |
| √18/2           | perfectible (racine)             | refusé (racine)       |
| 3√2/√4, √(9/2)  | mauvaise forme (message général) | refusé                |

v2 (attendue √5 + 2, sans forme) : 1/(√5 − 2), (√5 + 2)/1, (2√5 + 4)/2 refusés avec « pas la
forme demandée », sans dire quoi faire.

### Phase 0 proposée

Nouvelle forme exigée `exactNoRadicalDenominator` : celle de l'outil 62 (rien à calculer, fraction
et racine réduites), plus **aucune racine sous une barre de fraction**, à quelque profondeur que ce
soit. Juste : 3√2/2, 3/2 × √2, √2 × 3/2. Refusé avec un message : 3/√2 et 3√2/√4 → « Il reste une
racine au dénominateur. » ; 6√2/4 → « Réduis la fraction. » ; √18/2 → « Simplifie la racine. » ;
(√5 + 2)/1 → « Il reste un calcul à faire. ». Les deux défauts ensemble (6/(2√2)) : le message de la
racine d'abord. Valeur fausse : fausse, comme aujourd'hui.

Questions à David : (1) 1,5√2 juste (décimal exact, comme π/2 − 0,5 à l'outil 62) ? recommandé :
oui. (2) libellé de l'éditeur : « Toute écriture exacte réduite, sans racine au dénominateur » ?

### Réponse de David (2026-11-29)

« oui » aux deux questions : 1,5√2 juste ; libellé « Toute écriture exacte réduite, sans racine au
dénominateur ».

### Fait

- Forme exigée `exactNoRadicalDenominator` (`analyzeExactNoRadicalDenominator`,
  `exact-reduced-form.ts`) : racine (carrée ou d'indice n) sous une barre, à toute profondeur →
  « Il reste une racine au dénominateur. », dit d'abord ; sinon `analyzeExactReduced`. `EXACT_FORMS`
  (types) lu par les schémas Zod et l'éditeur. 45 tests ; preuve rouge : règle neutralisée → 12
  échecs ; 109 fichiers de `questions/__tests__` verts. Doc : `docs/systeme/questions.md`.
- Vu à l'écran (Playwright, admin local, port 5179) : option dans « Forme requise » des champs
  partagés, affichée une fois choisie, aucune erreur de console.
- Revue `code-reviewer` (Opus) : aucun bloquant, branchement complet. Hérités de l'outil 62, à
  trancher par David : (1) `3 × √2/2` refusé (« Il reste un calcul à faire. ») alors que
  `√2 × 3/2` est juste ; (2) `(3 × √2)/2` et `−3√2/2` écrit `(−3√2)/2` : perfectibles avec
  « La fraction peut être simplifiée. », message faux (contraintes cosmétiques, sans forme aussi).

- #3362 mergée le 2026-11-29 ; n° 77 passé au § 4 « Livré ».
- Entier × fraction (David, 2026-11-29, « je te suis » sur ma recommandation) : `3 × √2/2`,
  `√2/2 × 3`, `3 × (π − 1)/2` justes pour `exactReduced` (donc 77) : entier premier avec le
  dénominateur, numérateur sans coefficient (`isIntegerTimesReducedFraction`) ; `2 × π/4`,
  `3 × 2√2/5`, `1,5 × √2/2` restent refusés. Preuve rouge : 8 échecs. La case met `3 × √2/2` en
  orange (règle « produits » existante, comme `√2 × 3/2`) : signalé à David.
- Revue `code-reviewer` (Opus) : `3 × √2/2 × √3` accepté à tort (règle limitée à deux facteurs) ;
  hérité, corrigé aussi : fraction précédée d'un signe moins non vue (`2 × (−π/4)`, `−π/4 × 2`,
  `−3 × (−π/2)` acceptés à tort, `fractionOf`). Preuve rouge : 5 échecs. Laissés (hérités,
  mineurs) : `−(−3√2)` et `√3 × √2/2` acceptés.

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
  π¹, π²/π, −(−π), π/(−2) acceptés à tort). Question posée à David : 10⁻³, 2¹⁰, 3⁻¹ refusés
  (« calcul »).
- #3352 mergée le 2026-11-29.
- Puissances (David, 2026-11-29, « je te suis » sur ma recommandation, option 2 sur 3) : puissances
  de 10 justes (10⁻³, 10⁶), 2¹⁰ et 3⁻¹ refusés. Ajouté : notation scientifique (3 × 10⁻³) gardée
  aussi — extension de ma part, à signaler à David. Revue (Opus) : −3 × 10⁻³ refusé à tort,
  0 × 10³, 1 × 10³, 10^{−0} acceptés à tort, 3 × 10^99999999 + 1 → 34 s ; corrigé : vraie notation
  scientifique (un chiffre de 2 à 9 avant la virgule), exposant nul refusé, exposant > 1000 refusé
  sans calcul.
- #3355 mergée le 2026-11-29 ; n° 62 passé au § 4 « Livré » (f631f6e469).
- Remarque hors outil : (π − 1) × 0,5 est juste mais orange (« symboles de multiplication »), règle
  `products` existante.

## Historique

- 2026-11-29 : lot réservé par `pnpm outils lancer` (542f0780ea), worktree ouvert.
