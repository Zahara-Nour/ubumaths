---
title: Lot d'écarts formules-imbriquees (V438) — journal
date: 2026-12-29
status: en cours — phase 0 posée, réponse de David attendue
---

# Lot `formules-imbriquees` : V438

## Reprendre ici

_Mis à jour le 2026-12-29, avant toute PR._

- **État** : défaut reproduit et mesuré, aucun code écrit.
- **Prochaine action** : au go de David, tests rouges puis correctif amont repris dans le patch.
- **En attente de David** : la phase 0 ci-dessous.
- **Pièges en cours** : le patch corrige trois fichiers, dont deux minifiés ; mesurer la bonne forme (`{…{x}^2…}^2`), pas `x^{x^{…}}`, qui est rapide ; ne pas monter en 0.112.
- **Worktree / branche** : `../ubumaths-wt-ecarts-formules-imbriquees`, `fix/ecarts-formules-imbriquees`.

## Mesures (2026-12-29, `mathlive/ssr` 0.111.4 avec notre patch)

Le registre dit « exposants imbriqués » : c'est plus précisément un **groupe ou une parenthèse `\left…\right` qui porte un exposant ou un indice**, dans un autre. Temps en ms selon le nombre de niveaux :

| Forme                          | 5   | 8   | 10  | 12  | 14  | 16   | 18   |
| ------------------------------ | --- | --- | --- | --- | --- | ---- | ---- |
| `{…{x}^2…}^2`                  | 1   | 5   | 11  | 27  | 84  | 337  | 1299 |
| `\left(1+…\right)^2`           | 1   | 6   | 17  | 64  | 254 | 1029 | 4387 |
| `{…{x}_2…}_2`                  | 0   | 3   | 9   | 29  | 112 | 496  | 1845 |
| `x^{x^{…}}`, `((x)^2)^2`, etc. | < 2 | < 2 | < 2 | < 2 | < 2 | < 2  | < 2  |

Contenu du dépôt (`data/`, `src/lib/server`, `supabase/migrations`, `tests/fixtures`, lu ligne à ligne) : jamais plus de 2 niveaux. La base n'a pas été lue.

## Phase 0

- **Nominal** : toutes les formules gardent exactement le même rendu ; 18 niveaux passent de plusieurs secondes à quelques millisecondes.
- **Limite** : taille changée entre deux niveaux (`\Huge`, `\small`) : rapide aussi.
- **Erreur** : rien de nouveau, aucune formule refusée, aucune borne ajoutée.
- **Technique** : reprendre le correctif de MathLive 0.112 (arnog/mathlive, commit `4b44a30f`) dans `patches/mathlive-0.111.4.patch`, dans les trois fichiers.
- **Preuves** : nombre de rendus ou temps borné par niveau (rouge avant) ; rendu comparé avant et après sur les formules de `data/` et du Shtam, plus des formules tirées au hasard ; essai dans le navigateur.
