---
title: Écarts, lot fiche-pdf-themes (M82)
date: 2026-12-24
status: option 1 codée, PR ouverte
---

# Lot `fiche-pdf-themes` : le sens de AB dans le PDF d'une fiche partagée

## Reprendre ici

_Mis à jour le 2026-12-24, PR ouverte._

- **État** : option 1 codée (accord de David, 2026-12-24), revue et audit sans finding bloquant.
- **Prochaine action** : PR mergée → clore M82 au registre, lot « fait », archiver ce journal.
- **En attente de David** : rien.
- **Pièges** : `line-contents.ts` lit avec le client service, ses appelants sont comptés par
  `line-contents-appelants.test.ts` ; `VISIBLE_KEYS` (`shared-worksheet.ts`) retire toute clé non listée.
- **Worktree / branche** : `../ubumaths-wt-ecarts-fiche-pdf-themes`, `fix/ecarts-fiche-pdf-themes`.

## Constat (2026-12-24)

Trois chemins composent le PDF sans connaître les thèmes, donc avec « longueur » : le lien du
cahier, le lien du cours, et le sujet d'évaluation passée ouvert par un élève avec compte
(`get_assessment_worksheet_for_student`). L'élève qui ouvre une fiche distribuée n'est pas touché.

**Ce qui change à l'impression** (sonde sur 57 écritures, `buildWorksheetCopy` puis
`generateWorksheetTypst`, dans les deux sens) : 14 diffèrent, surtout les fractions et les primes.
`AB`, `AB^2`, `AX=B`, `AB+BA`, `P^(-1)AP` s'impriment pareil.

| Écriture | Longueur (lien, aujourd'hui) | Produit (PDF du prof)    |
| -------- | ---------------------------- | ------------------------ |
| `~AB/2~` | AB sur 2                     | A, puis B sur 2          |
| `~A'B~`  | A'B                          | erreur imprimée en rouge |

**En prod** (lecture seule) : 947 exercices, 929 avec un thème, **0** dans les groupes Matrices et
Graphes. Aucun PDF n'est donc faux aujourd'hui.

## Options

1. **Serveur, sans migration** : `forVisitor` et la route de l'élève lisent les thèmes comme ils
   lisent déjà le contenu (depuis L237), et envoient le seul mot « longueur » ou « produit ».
2. **Migration** : `worksheet_reader_payload` transmet les thèmes (piste notée dans le lot).
3. **Laisser**, et clore ou suspendre M82.

Question d'accès (options 1 et 2) : le lecteur d'une fiche, qui lit déjà l'énoncé, apprendrait en
plus si AB y est un produit. Personne n'ouvre de fiche en plus.

## Fait (2026-12-24)

David choisit l'option 1. `withLineCapitalPairs` (`line-contents.ts`), appelée par `forVisitor` et
par la route de l'élève. Thèmes illisibles : journalisé, la fiche s'ouvre en « longueur » (remarque
de l'audit). Preuves : `sens-ab-lien-partage.test.ts` (quatre chemins, jusqu'au Typst),
`worksheet-by-share-token.test.ts` (vraie base), `e2e/verifs/fiche-sens-ab-lien.spec.ts` (PDF
téléchargé par le lien du cahier, image relue).
