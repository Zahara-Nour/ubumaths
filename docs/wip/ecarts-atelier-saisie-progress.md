---
title: Lot d'écarts atelier-saisie — journal
date: 2026-12-04
status: en cours
---

# Lot d'écarts `atelier-saisie`

## Reprendre ici

_Mis à jour le 2026-12-04, avant la PR._

- **État** : les neuf écarts tranchés sont corrigés, commités sur la branche, docs système à jour,
  vérification `e2e/verifs/atelier-saisie.spec.ts` verte (Chrome, iPhone). E96, E97 clos
  (périmés). · **Prochaine action** : revue Opus, puis PR et merge ; barrer les lignes au
  registre, clore le lot. · **En attente de David** : rien.
- **Pièges** : `(-1)^n 2^n` sur la LIGNE de calcul (parseur LaTeX) reste refusé : hors du cas réel
  (la carte de suite), non touché. Sonde locale `tests/ecarts/sonde-atelier-saisie.test.ts`,
  jamais commitée.
- **Worktree / branche** : `../ubumaths-wt-ecarts-atelier-saisie`, `fix/ecarts-atelier-saisie`.

## Historique

- 2026-12-04 : L144 rangé dans `fiches-2`, V210 dans `mathast-integrales`, V211 dans
  `atelier-saisie`, V212 dans un lot neuf `mathast-limites-2` ; lot `atelier-saisie` pris.
- Sonde (`runInput`, une session par cas) :
  - V136 : `.résoudre sin(x) = 2sin(10°) dans [0;360]` → `S = {arcsin(2sin(10°)) ; π − arcsin(…)}`
    (radians, intervalle en degrés). Confirmé.
  - V179 : `f(x) = x^2 sur [0;+∞[` puis `f(-1)` refusé, mais `f\left(-1\right)` et `f((-1))`
    rendent 1. Confirmé.
  - V180 : `g` par morceaux, `k(x) = g(x) + 1`, `.domaine k` → « Je n'ai pas su lire cette
    expression » ; `.domaine g` répond « ℝ (réunion des conditions) ». Confirmé.
  - V181 : `L = 1/3 ; 2 ; 3` passe désormais ; `L = 1e-7 ; 2 ; 3` → `.stats L` FAUX
    (minimum ≈ −4,28 : `1e-7` relu comme `1e − 7`). Confirmé, pire que la ligne.
  - V182 : `.stats L + 1`, `2L`, `L(2)` → « L est une liste : utilise .stats L ». Confirmé.
  - V183 : `A\left(1;2\right)` → « Il manque \right… » ; `A(1 ; 2)` en texte → phrase du point.
  - V184 : `.simplifier 90° + 1` → `90° + 1` ; la ligne `90° + 1` est refusée. Confirmé.
  - V185 : `C(10 ; 3)` → phrase du point ; `3 parmi 10` non lu ; `binom(10 ; 3)` = 120.
  - V186 : `.stats 1 ; 2 : 1,5 ; 3` → effectif 4,5 ; `.stats 1, 2, 3` lue, `.stats 1 2 3`
    refusée. Confirmé.
  - V211 : `u(n) = (-1)^n 2^n` → carte en erreur. Confirmé.
  - E96, E97 : vérifications `#1305` et « un point tapé » vertes (Chrome, Safari) : attendus mis
    à jour le 2026-12-01 avec David → clos sans code.
- 2026-12-04 : V182 fait (430d33115a) : « Dans .stats, écris L seule : .stats L » ; pour
  `.ajustement`, « Dans .ajustement, écris M seule. » (même idée, sans exemple).

## Phase 0 (posée le 2026-12-04, tranchée le même jour)

Recommandation de la session entre crochets. **David : « je te suis » (2026-12-04) : les neuf
recommandations sont retenues.**

1. V136 : `.résoudre sin(x) = 2sin(10°) dans [0;360]` → [valeurs approchées en degrés,
   `x ≈ 20,3° ou x ≈ 159,7°`].
2. V179 : `f(x) = x^2 sur [0;+∞[`, `f\left(-1\right)` → [même refus que `f(-1)`, la valeur jugée
   une fois calculée].
3. V180 : `.domaine k` avec `k(x) = g(x) + 1`, g par morceaux → [refus clair : « .domaine ne
   sait pas encore lire une fonction qui cite une fonction par morceaux. »].
4. V181 : `L = 1e-7 ; 2 ; 3`, `.stats L` → [minimum 0,0000001 : écrire les nombres sans
   exposant, 15 chiffres au plus].
5. V183 : `A(1;2)` tapé dans le champ de maths → [même phrase qu'en texte].
6. V184 : `.simplifier 90° + 1` → [même refus que la ligne `90° + 1`].
7. V185 : `C(10 ; 3)` → [lire `3 parmi 10` (120) ; `C(10 ; 3)` garde la phrase du point en
   ajoutant « pour une combinaison, écris 3 parmi 10 »].
8. V186 : `.stats 1 ; 2 : 1,5 ; 3` → [refus : « un effectif est un nombre entier »] ;
   `.stats 1, 2, 3` lu et `.stats 1 2 3` refusé → [rien à changer].
9. V211 : `u(n) = (-1)^n 2^n` → [lue comme `(-1)^n × 2^n`].

## Correctifs (2026-12-04)

- V182 : phrase tranchée (430d33115a). V181 : `written` (context-lists.ts), 15 chiffres au plus
  EN TOUT (le zéro de `0,…` compté, c'est ce que relit `.ajustement`).
- V186 : refus d'un effectif non entier ; trois tests qui l'acceptaient (`1/2 ; 1/2`, tolérance
  `0,99999999999999`, sortie figée `3.5 ; 4`) mis à jour.
- V183, V185 : `pointNotationRefusal` lit `\left( \right)` ; `3 parmi 10` → `binom(10 ; 3)`.
- V184 : garde d'unités sur un argument de commande lu en entier, sans lettre (sinon
  `cos(20°)x` était refusé).
- V179 : `callsIn` (parenthèses équilibrées), `\left` retiré, `(-1)` écrit `-1`.
- V211 : un nombre suivi de `^` après une espace démarre un produit (Pratt et RD).
- V180 : refus de `.domaine k` ; la phrase des autres commandes ne propose plus `.domaine k`.
- V136 : `approximateDegreeValues` ; deux tests de `solve-lecture` qui figeaient arcsin / arccos.
