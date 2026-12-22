---
title: Lot d'écarts outillage-maxbuffer
date: 2026-12-22
status: terminé
---

# Lot `outillage-maxbuffer` (L236)

## Reprendre ici

- **État** : lot fini, #4445 mergée le 2026-12-22 ; L236 barré au registre.

## Journal

### 2026-12-22 : vérification de l'écart, puis correction

L236 nomme quatre scripts. Vérifié dans le code avant de corriger :

| Script                    | Appel `git`                                    | Avant            | Taille lue aujourd'hui |
| ------------------------- | ---------------------------------------------- | ---------------- | ---------------------- |
| `check-doc-a-jour.ts`     | `ls-files`, `diff` (fonction `git`)            | **déjà** 64 Mio  | —                      |
| `docs-a-reverifier.ts`    | `ls-files`, `log` (fonction `git`)             | **déjà** 256 Mio | —                      |
| `check-doc-refs.ts`       | `ls-files` de `docs/systeme`, `docs/pratiques` | 1 Mio (défaut)   | moins de 260 Ko        |
| `migrer-diese.ts`         | `diff --name-only`, `ls-files --others`        | 1 Mio (défaut)   | selon la branche       |
| `check-doc-links.ts`      | `ls-files 'docs/*.md'`                         | 1 Mio (défaut)   | 87 Ko                  |
| `check-barrel-exports.ts` | `ls-files` des `index.ts` de composants        | 1 Mio (défaut)   | 2 Ko                   |

Donc l'écart était faux pour deux des quatre scripts (déjà corrigés), vrai pour les deux autres.
`check-doc-links` et le premier appel de `check-barrel-exports` n'étaient pas nommés mais font le
même appel sans tampon : même ligne ajoutée, pour qu'aucun `git ls-files` des scripts ne reste au
tampon par défaut. Aucun n'échoue aujourd'hui (la liste entière du dépôt fait 1,6 Mio, celles-ci
sont loin du seuil) : bug latent, rien de visible.

Pas de test ajouté : une option de `execFileSync`, sans logique. Vérifié en lançant les commandes.
Revue : aucune (outillage, moins de 30 lignes, sans logique).
