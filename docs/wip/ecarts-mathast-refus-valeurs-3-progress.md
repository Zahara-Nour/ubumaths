# Lot d'écarts `mathast-refus-valeurs-3`

## Reprendre ici

_Mis à jour le 2026-12-07, à l'ouverture de la PR._

- **État** : phase 0 validée ; correctif, tests et revue Opus faits, PR ouverte. · **Prochaine
  action** : CI verte → merge, barrer V246, clore le lot. · **En attente de David** : rien. ·
  **Pièges en cours** : aucun. · **Worktree / branche** :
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

**Validée par David le 2026-12-07** (« je te suis »).

## Correctif

1. `domainRefusalIn` (`cli/core/value-refusal.ts`) : dans un calcul avec i, un appel `ln`/`log`
   refusé « pas un nombre réel » prend la phrase du logarithme.
2. Tests dans `cli/web/__tests__/refus-hors-du-domaine.test.ts` (Atelier + `WebReplEngine`) :
   `i*ln(sqrt(-4))` vérifié rouge avant le correctif ; `ln(sqrt(-4))` sans i et `i*ln(1/0)` gardent
   leur phrase. Tests du CLI mathAST verts (2 309).

## Revue Opus (2026-12-07)

Aucun finding important. Limite connue, laissée (aucun cas réel d'élève) : `i*ln(abs(sqrt(-4)))`
reçoit la phrase du logarithme alors que |2i| = 2 ; avant, la phrase « pas un nombre réel » y était
aussi fausse. La vraie cause est le calcul décimal qui ne calcule pas `sqrt(-4)` en complexe.
