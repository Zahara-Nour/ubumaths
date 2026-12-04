# Lot d'écarts `questions-correction`

## Reprendre ici

_Mis à jour le 2026-12-04, avant la première PR._

- **État** : L87 corrigé sur la branche (preuve verte), pas encore de PR. V137, V156, E95 vérifiés
  (toujours vrais), en phase 0.
- **Prochaine action** : appliquer les réponses de David aux trois questions ci-dessous, tests rouges
  d'abord, puis une seule PR pour les quatre écarts.
- **En attente de David** : les réponses aux questions V137, V156 et E95 (§ Phase 0).
- **Pièges en cours** : V137 et V156 touchent mathAST (pas en même temps qu'un lot mathAST) ; preuves
  rejouées par `ECARTS_PREUVES=1 pnpm exec vitest run --project=ecarts <fichier> -t <id>`.
- **Worktree / branche** : `../ubumaths-wt-ecarts-questions-correction` · `fix/ecarts-questions-correction`.

## Écarts du lot

| Écart | Constat vérifié le 2026-12-04                                                                          | État                     |
| ----- | ------------------------------------------------------------------------------------------------------ | ------------------------ |
| L87   | horloge à régler en option d'un choix : aucun refus                                                    | corrigé (refus, message) |
| V137  | `√2` ou `2^(1/2)` pour `4^(1/4)` : « faux » ; `areEquivalent` ne voit pas l'égalité                    | phase 0                  |
| V156  | `(3−x)(−5x−3)` pour `(x−3)(5x+3)` : `bad_form` (contrainte `form`, comparée à l'écriture de l'attendu) | phase 0                  |
| E95   | `7√(1/2)` pour `7/√2` : la remarque « Simplifie la racine » (erreur) passe devant « forme acceptable » | phase 0                  |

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

## Phase 0

Questions posées à David le 2026-12-04 (réponses à recopier ici).
