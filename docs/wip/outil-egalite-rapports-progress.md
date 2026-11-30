---
title: Outil egalite-rapports — case « égalité de rapports de longueurs » (outil 68)
date: 2026-11-30
status: phase 0 envoyée le 2026-11-30, en attente de David
---

# Outil egalite-rapports

## Reprendre ici

_Mis à jour le 2026-11-30, à l'ouverture._

- **État** : outil 68 vérifié manquant en partie, phase 0 envoyée · **Prochaine action** : attendre la
  réponse de David (Q1 à Q4), puis tests rouges · **En attente de David** : phase 0 · **Pièges en cours** :
  `src/lib/questions/generator/__tests__/sonde-thales.test.ts` = sonde non suivie, à transformer en vrai
  test (ne pas la supprimer sans le dire) · **Worktree / branche** : `../ubumaths-wt-outil-egalite-rapports`,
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
