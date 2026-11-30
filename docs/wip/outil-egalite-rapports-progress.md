---
title: Outil egalite-rapports — case « égalité de rapports de longueurs » (outil 68)
date: 2026-11-30
status: phase 0 validée le 2026-11-30, PR ouverte
---

# Outil egalite-rapports

## Reprendre ici

_Mis à jour le 2026-11-30, PR de l'outil 68 ouverte._

- **État** : outil 68 codé, PR ouverte · **Prochaine action** : merge par `pnpm pr:merger`, puis ligne 68
  au § 4 « Livré » d'`outils-manquants.md` et lot clos · **En attente de David** : requête de vérification
  en prod (MCP « Unauthorized ») : aucun modèle du prof avec une attendue `\frac{XY}{ZT}=…` ? ·
  **Pièges en cours** : aucun · **Worktree / branche** : `../ubumaths-wt-outil-egalite-rapports`,
  `feat/outil-egalite-rapports`

## Source

- `outils-manquants.md` § 1, ligne 68 ; point 3-059 (« Écrire l'égalité de Thalès »).
- Chantier `idees-3e-thales` (archivé), Q3 : relevé 3G20-2, aujourd'hui le QCM 034e6b74.

## Constat (2026-11-30)

Sonde : case maths, `capitalPairs: 'length'`, réponse attendue
`\frac{AM}{AB}=\frac{AN}{AC}=\frac{MN}{BC}`.

| Réponse de l'élève             | Verdict aujourd'hui                    |
| ------------------------------ | -------------------------------------- |
| `MA/BA = AN/AC = NM/BC`        | juste (l'ordre des lettres passe déjà) |
| `AN/AC = AM/AB = MN/BC`        | faux, « pas sous la forme demandée »   |
| `AB/AM = AC/AN = BC/MN`        | faux                                   |
| `AM/AB = AN/AC` (deux)         | faux, message générique                |
| `AB/AM = AN/AC = MN/BC` (mêlé) | faux, message générique                |

Manquent : l'ordre des rapports, l'inversion de tous les rapports, des messages qui disent l'erreur.

## Historique

- 2026-11-30 : session ouverte (réservation par `pnpm outils lancer`), constat, phase 0 envoyée.
- 2026-11-30 : David suit les recommandations (« je te suis ») : Q1 rapport manquant faux ; Q2 `AM/AN = AB/AC`
  et produit en croix faux ; Q3 a, aucune syntaxe (case reconnue à son attendue, mode longueur) ; Q4 code
  côté validation (`src/lib/questions/ratio-equality.ts`), rien dans mathAST.
- 2026-11-30 : codé. Branché dans `answer-validator.ts` (case seule, appariement `orderIndependent`, forme
  appariée, exclusion de l'arrondi). Revue `code-reviewer` (Opus) : rien de bloquant ; corrigés : rapport
  écrit deux fois en plus des attendus (faux, « Tu as écrit deux fois le même rapport. », message ajouté
  hors phase 0), inégalité dans la chaîne (« Écris une égalité de rapports. »), JSDoc déplacée. Laissés :
  parenthèses autour d'un rapport et chaîne finie par `= 2/3` refusées (« pas l'égalité attendue »).
  Rien de neuf à l'écran (case maths ordinaire, messages par le circuit existant) : verdicts testés de bout
  en bout (`generateInstance` → `validateAnswer`). Prod non vérifiée (MCP refusé) : base locale et
  migrations sans aucune attendue de ce genre (revue).
