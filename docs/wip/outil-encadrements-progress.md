---
title: Lot d'outils « encadrements » (n° 81, puis 80)
date: 2026-12-01
status: outils 81 (#3518) et 80 (#3528) livrés ; variation de 7d411132 après deploy:prod
---

# Lot `encadrements` — journal

## Reprendre ici

_Mis à jour le 2026-12-01, après #3528._

- **État** : outils 81 (#3518) et 80 (#3528) livrés sur `main`, pas encore en prod.
- **Prochaine action** : après le `deploy:prod` de David, nouveau worktree `../ubumaths-wt-outil-encadrements`
  (branche `feat/encadrement-amplitude-7d411132`) : variation « Donne un encadrement de … d'amplitude h »
  de 7d411132 (fiche `publies-7d411132-0`, règles du § Outil 80), migration de contenu, relecture dans
  `/dev/modeles`, `db:migrate` seulement quand #3528 est dans `origin/production`.
- **En attente de David** : `pnpm deploy:prod` (livre #3528).
- **Pièges en cours** : `caseN` non évaluable hors correction complète (`isBlankValueCorrect`) ;
  une comparaison par règle `custom` (pas de « et ») ; message « bornes échangées » à porter par la
  `description` de la règle de la case 1.
- **Worktree / branche** : aucun (retiré par `pr:merger`).

## Lot

Outils de [outils-manquants.md](outils-manquants.md) : 81 (encadrement écrit à l'envers, modèle
b720edd7 v5), puis 80 (règle de validation sur deux cases, modèle 7d411132). Décision d'origine :
[journal idees-format archivé](../archive/wip/idees-format/idees-format-progress.md) § Passe 2
tranchée (« plus tard » le 2026-11-28, repris par la décision du 2026-11-30 : tout faire).

## Outil 81 — encadrement écrit à l'envers

Mesure du 2026-12-01 (`validateAnswer`, réponse attendue `-2<x\leqslant 3`) :

| Réponse tapée     | Verdict aujourd'hui |
| ----------------- | ------------------- |
| `-2<x\leqslant 3` | juste               |
| `3\geqslant x>-2` | **refusée**         |
| `3>x>-2`          | refusée (attendu)   |
| `-2<x<3`          | refusée (attendu)   |

Même chose pour une inégalité simple : attendu `x\leqslant 3`, `3\geqslant x` est **refusée**.

### Phase 0 validée (David, 2026-12-01)

« je valide » : `3 ⩾ x > −2` juste ; `3 > x > −2` faux avec le message de l'erreur prévue
`−2 < x < 3` ; `3 ⩽ x < −2` faux ; `x > −2 et x ⩽ 3` **non** (pas lu).

### Code

Cause mesurée : la valeur de `3 ⩾ x` était déjà jugée juste (`MIRRORED_RELATION`), c'est la
comparaison d'écriture de `checkForm` (attendue = modèle de forme) qui refusait ; pour la chaîne,
`relationsEquivalent` comparait membre à membre l'arbre imbriqué, sans retournement global.

- `mathAST/comparison-backwards.ts` : la comparaison lue de droite à gauche ;
- `relationsEquivalent` : chaîne comparée à plat, à l'endroit ou retournée (corrige au passage
  `x > −2 ⩽ 3`, accepté jusque-là pour `−2 < x ⩽ 3`) ;
- `checkForm` : la réponse retournée qui s'écrit comme l'attendue passe la forme.

### Livré

#3518 mergé le 2026-12-01 (revue Opus : chaînes d'égalités et d'implications laissées à la
comparaison maillon par maillon, corrigé avant la PR).

## Outil 80 — règle de validation sur deux cases

Fiche d'origine (page de la passe 2, `publies-7d411132-0`) : « Donne un encadrement de √2
d'amplitude 0,5 » ; 1,2 < √2 < 1,7 et 1 < √2 < 1,5 justes tous les deux. Le modèle 7d411132
demande aujourd'hui « deux multiples consécutifs » : une seule réponse juste, il reste tel quel.

Mesure : une règle (`validationRules`) ne reçoit que la réponse de SA case
(`evaluateValidationRules` → contexte `answer`, `numericAnswer`, variables du tirage).

### Phase 0 (proposée le 2026-12-01)

Exemple : « Donne un encadrement de √2 d'amplitude 0,5 : ? < √2 < ? »

| L'élève écrit  | Verdict proposé                                                           |
| -------------- | ------------------------------------------------------------------------- |
| 1 < √2 < 1,5   | juste                                                                     |
| 1,2 < √2 < 1,7 | juste                                                                     |
| 1,4 < √2 < 1,9 | juste                                                                     |
| 1,5 < √2 < 2   | case 1 fausse : « 1,5 n'est pas plus petit que √2 »                       |
| 1 < √2 < 1,6   | case 2 fausse : « l'écart entre tes deux bornes doit être 0,5 »           |
| 1,7 < √2 < 1,2 | les deux fausses, message de l'erreur prévue « bornes échangées »         |
| 1,3 < √2 < 1,5 | case 2 fausse (écart 0,2 : l'amplitude demandée est 0,5, pas « au plus ») |

Questions :

1. **Comment le prof écrit la règle.** (a, recommandé) Dans une règle « expression », il peut
   nommer les autres cases : `case1`, `case2`. Case 1 : `answer < {{x}}` ; case 2 :
   `answer > {{x}}` et `answer - case1 == {{h}}`. Outil général, servira ailleurs (somme de deux
   cases, produit…). (b) Une règle « encadrement » toute faite (nombre, amplitude), messages
   écrits d'avance, mais qui ne sert qu'à ça.
2. **Amplitude** : exactement 0,5 (comme le tableau) ou « 0,5 au plus » (1,3 < √2 < 1,5 juste) ?
3. **Bornes en fraction** (5/4 < √2 < 7/4) : refusées (« par des décimaux », BO) ou acceptées ?
4. **La variation du modèle 7d411132** (fiche `publies-7d411132-0`) : dans ce chantier, juste après
   l'outil (migration de contenu, PR à part), ou laissée à une session de modèles ?

Réponse de David (2026-12-01) : « je te suis » → **1 : (a)** (`case1`, `case2` dans une règle
« expression ») ; **2 : exactement h** (le tableau, 1,3 < √2 < 1,5 faux). Les questions 3 et 4
n'avaient pas de recommandation : reposées, puis recommandations données, « je te suis » :
**3 : fractions acceptées** (comportement actuel des cases `rulesSuffice`, rien à coder) ;
**4 : variation de 7d411132 dans ce chantier**, après l'outil : PR outil → `deploy:prod` par David
→ PR de la variation → `db:migrate` (modèle publié, outil d'abord en prod).

### Code (2026-12-01)

- `validation-rule-evaluator.ts` : `EvaluationContext.blankAnswers`, `substituteBlankAnswers`
  (`caseN` → valeur ; case absente, vide ou illisible → règle non évaluable, case fausse).
- `answer-validator.ts` : `withBlankAnswers` à l'entrée de `validateBlanks` / `detailBlanks`, avant
  `gradedPart` (numéros du modèle, figures de travail comprises), « x = » et « ° » retirés.
- Tests : `answer-validator-rules-other-blanks.test.ts` (15). Doc : `docs/systeme/questions.md` § règles.
- Revue Opus : rien de bloquant ; corrigés : « x = 1 » / « 50° » illisibles pour `caseN`, repli
  LaTeX → valeur case par case.

### Livré

#3528 mergé le 2026-12-01.
