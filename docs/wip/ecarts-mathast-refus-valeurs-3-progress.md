# Lot d'écarts `mathast-refus-valeurs-3`

## Reprendre ici

_Mis à jour le 2026-12-07, à l'ouverture du lot._

- **État** : V246 reproduit ; phase 0 posée à David. · **Prochaine action** : sa réponse, puis
  test rouge et correctif dans `cli/core/value-refusal.ts`. · **En attente de David** : phase 0
  ci-dessous. · **Pièges en cours** : aucun. · **Worktree / branche** :
  `../ubumaths-wt-ecarts-mathast-refus-valeurs-3` / `fix/ecarts-mathast-refus-valeurs-3`.

---

Suite de `mathast-refus-valeurs-2` (#3750, journal dans `docs/archive/wip/`).

## Sonde du 2026-12-07

Par `pnpm math` :

| Saisie           | Réponse aujourd'hui                                                    |
| ---------------- | ---------------------------------------------------------------------- |
| `i*ln(sqrt(-4))` | « Le résultat n'est pas un nombre réel. » (V246 : toujours vrai)       |
| `ln(sqrt(-4))`   | « Le résultat n'est pas un nombre réel. » (pas de i : phrase juste)    |
| `i*ln(2i)`       | « Le logarithme n'est défini que pour un nombre strictement positif. » |
| `i*sqrt(-4)`     | `isqrt(-4)` (calcul de complexes, accepté)                             |

Cause : dans un calcul avec i, `domainRefusalIn` contrôle les appels à `ln`. Le calcul décimal de
`ln(sqrt(-4))` bute d'abord sur `sqrt(-4)` et rend la raison de la racine, d'où la phrase « pas un
nombre réel ».

## Phase 0

Posée le 2026-12-07 :

1. Dans un calcul avec i, `i × ln(√(-4))` est refusé avec la phrase du logarithme (« Le logarithme
   n'est défini que pour un nombre strictement positif. »), comme `i × ln(2i)`.
2. Sans i, `ln(√(-4))` garde « Le résultat n'est pas un nombre réel. » (la racine n'existe pas
   dans les réels).
