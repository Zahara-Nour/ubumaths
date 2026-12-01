---
title: Lot d'outils « encadrements » (n° 81, puis 80)
date: 2026-12-01
status: outils 81 (#3518) et 80 (#3528) livrés ; variation de 7d411132 en PR, merge après le deploy:prod de #3528
---

# Lot `encadrements` — journal

## Reprendre ici

_Mis à jour le 2026-12-01, PR de la variation de 7d411132 ouverte._

- **État** : outils 81 et 80 sur `main` ; #3518 en prod (0.123.0), **#3528 PAS en prod** (mergée
  13 min après le déploiement). Variation 3 de 7d411132 écrite, vérifiée, PR ouverte, **non mergée**.
- **Prochaine action** : quand `git merge-base --is-ancestor 6754fdc289 origin/production` répond
  oui → `pnpm pr:merger <n>` de la PR de la variation, puis `db:migrate` (rien d'autre en attente :
  `migration list --linked`), puis archiver ce journal (lot fait).
- **En attente de David** : un `pnpm deploy:prod` qui livre #3528.
- **Pièges en cours** : ne PAS merger avant ce déploiement (un `db:migrate` d'une autre session
  pousserait la variation, jugée sans `case1` en prod) ; `.verifier.ts` non suivi dans
  `scripts/questions/2de-encadrement-amplitude/` (à retirer, accord de David).
- **Worktree / branche** : `../ubumaths-wt-outil-encadrements` · `feat/encadrement-amplitude-7d411132`
  · serveur de dev 5176, lien `https://serveur.tail99357e.ts.net:8444/`.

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

## Variation 3 de 7d411132 — encadrement libre d'amplitude h (2026-12-01)

Lot `scripts/questions/2de-encadrement-amplitude/` (7d411132 relevé en prod, identique au fichier de
`2de-nombres-publies`). Variation ajoutée à la fin (indice 2) :

- Mêmes tirages que la variation 1 (√2, √3, √5, √7, π, 2/7, 5/3 ; h = 0,5 / 0,2 / 0,05) ; énoncé
  « On donne √2 = 1,414213…. Donne **un** encadrement de ce nombre d'amplitude 0,5 : l'écart entre
  les deux bornes doit être 0,5. » ; `? < √2 < ?`.
- Cases `rulesSuffice` (attendu = les deux multiples consécutifs, simple exemple). Case 1 :
  `answer < {{x}}` (« Ta borne de gauche doit être plus petite que le nombre : la plus petite borne va
  à gauche. ») ; case 2 : `answer > {{x}}` et `answer - case1 == {{h}}` (variable `h = 1/q`).
- Corrigé : les trois conditions, l'exemple des multiples consécutifs, « on peut décaler les deux
  bornes du même écart ».
- 11 specs (tableau de la phase 0, fractions, π à 0,05) : `checkTemplate` vert ;
  `migration-contenu.ts` → `20261201062922_questions_2de_encadrement_amplitude_contenu.sql` ;
  `migrations-contenu-publie.test.ts` vert ; migration jouée en base locale (`db:a-jour`).
- Vu à l'écran (Playwright, `/dev/modeles`, tirage 2/7 à 0,5) : 0 ; 0,5 et 0,1 ; 0,6 et 1/4 ; 3/4 justes,
  0,3 ; 0,8 et 0 ; 0,4 faux, 0,5 ; 0 faux avec les deux messages de bornes.
