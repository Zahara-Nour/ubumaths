# Lot d'écarts `questions-correction`

## Reprendre ici

_Mis à jour le 2026-12-05, à l'ouverture de la PR._

- **État** : les quatre écarts corrigés (L87, E95, V156, V137) ; revue `code-reviewer` (Opus) sans
  finding bloquant ; PR ouverte, CI en cours.
- **Prochaine action** : merge à la CI verte ; puis, sur `main`, barrer L87, V137, V156, E95 au
  registre, `fait (#PR, date)` dans `ecarts-lots.md`, journal archivé.
- **En attente de David** : rien.
- **Pièges en cours** : aucun.
- **Worktree / branche** : `../ubumaths-wt-ecarts-questions-correction` · `fix/ecarts-questions-correction`.

## Écarts du lot

| Écart | Constat vérifié le 2026-12-04                                                                          | État                     |
| ----- | ------------------------------------------------------------------------------------------------------ | ------------------------ |
| L87   | horloge à régler en option d'un choix : aucun refus                                                    | corrigé (refus, message) |
| V137  | `√2` ou `2^(1/2)` pour `4^(1/4)` : « faux » ; `areEquivalent` ne voit pas l'égalité                    | corrigé                  |
| V156  | `(3−x)(−5x−3)` pour `(x−3)(5x+3)` : `bad_form` (contrainte `form`, comparée à l'écriture de l'attendu) | corrigé                  |
| E95   | `7√(1/2)` pour `7/√2` : le juge « sans racine au dénominateur » refuse (« Simplifie la racine »)       | corrigé                  |

## Journal

### 2026-12-04

- Lot réservé (15d2f651f2), worktree ouvert.
- **L87** : `choiceBlockErrors` refuse une horloge à régler dans un choix, comme le cercle
  trigonométrique (message « Une horloge à placer doit être au premier niveau… »). Preuve verte, tests
  du générateur verts (1479).
- **V137** : sonde `areEquivalent('2^{1/2}', '4^{1/4}')` → `false` (valeurs numériques égales) ;
  `2` pour `8^{1/3}` → `true`. Cause dans mathAST, proche de V199 (lot `mathast-equivalence`).
- **V156** : sonde `validateAnswer` sur `(x-3)(5x+3)` : `(5x+3)(x-3)` juste ; `(3-x)(-5x-3)`,
  `-(3-x)(5x+3)`, `(-x+3)(-5x-3)`, `-(x-3)(-5x-3)` → `bad_form` (contrainte `form` stricte par défaut).
- **E95** : variation `k/√n` de 96ede34c, `requiredForm: exactNoRadicalDenominator`. Le juge de forme
  dit « acceptable » (juste, forme à améliorer), mais les remarques cosmétiques de la case (règle de
  superflu « Simplifie la racine », outil 95, f0a844a20f) rendent `bad_form`, qui l'emporte : la carte
  affiche « Faux ». Le test #1628 de la nuit attend « forme à améliorer ».

### 2026-12-05

- **E95**, cause précisée : c'est le juge `exactNoRadicalDenominator` lui-même qui refusait
  `√(1/2)` (défaut `radical` de l'outil 62). Nouvelle analyse `rootOfFraction` → verdict
  `acceptable`, message « La réponse est juste, mais pas écrite sous la forme demandée. ». Le test
  d'outil 77 qui figeait `√(9/2)` refusé est changé (décision de David du jour).
- **V156** : `sameFactorsUpToSign` dans `checkForm` (`cosmetic-transforms.ts`). Première version
  par forme canonique abandonnée : elle effaçait les écritures dans un facteur (`sin(x)^2` contre
  `sin^2(x)`, oracle des primitives rouge ; `(5x + 4 − 1)` accepté). Version retenue : opposé écrit
  terme à terme, passé par la chaîne cosmétique, comparé écriture contre écriture.
- Suites `src/lib/utils`, `src/lib/mathAST`, `src/lib/questions` : 38 318 verts.
- Docs : `systeme/questions.md` (E95), `systeme/mathast/convention-equivalence.md` (V156, V137).
- **V137** (agent `mathast-expert`, vérifié) : `normalizeSqrt` (branche B1) gardait l'indice
  d'origine (`⁴√4` ≠ `√2`). `reduceRadicalIndex` (indice minimal) dans `normalize.ts`, et dans
  `algebraic.ts` (`mulRadicalList`, division de radicaux). Preuve verte ; 38 343 tests verts.
  Laissé : `mulRadicals` de `radical.ts` (hors chemin de la forme normale, `_indexGcd` inutilisé).

## Phase 0

Questions posées le 2026-12-04, recommandations données le 2026-12-05, « ok » de David le
2026-12-05 :

- **V137** : √2 pour 4^(1/4) → « bonne valeur, pas la forme demandée » (comme 2 pour 8^(1/3)).
- **V156** : toute factorisation complète et juste est juste, quels que soient les signes des
  facteurs (mêmes facteurs à un signe près, tout ordre).
- **E95** : 7√(1/2) pour 7/√2 → case orange, « juste, mais pas écrite sous la forme demandée ».

## Revue (2026-12-05)

`code-reviewer` (Opus) : rien de bloquant. Repris : commentaire de `hasRootOfFraction` (toute
racine d'une fraction, ∛(1/2) compris) ; invariant « indice minimal » dit non garanti par
`createRadical`, `mulRadicalsSameIndex`, `mulRadicals` (sans appelant hors de `radical.ts`).
Laissés : coût d'un `integerNthRoot` de plus par racine carrée (négligeable) ; `(3 − x)²` pour
`(x − 3)²` toujours refusé pour la forme (puissances hors V156, côté prudent) ; `√(8/9)` acceptable
(lettre de la décision, aucune réponse du modèle n'y mène). Relevé hors périmètre, non inscrit (pas
de cas réel) : `areEquivalent('\sqrt{2}', '\sqrt[1000]{2^{500}}')` ne rend pas la main, sur `main`
aussi.
