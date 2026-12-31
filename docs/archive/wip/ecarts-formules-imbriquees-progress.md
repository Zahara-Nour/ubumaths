---
title: Lot d'écarts formules-imbriquees (V438) — journal
date: 2026-12-29
status: terminé — #4851 mergée le 2026-12-29
---

# Lot `formules-imbriquees` : V438

## Terminé le 2026-12-29

- V438 corrigé et mergé (#4851), en prod. Rien ne reste.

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

## Résultat (2026-12-29)

- Tests rouges avec l'ancien patch (7 échecs), verts avec le nouveau.
- Rendu avant et après, `mathlive-ssr.min.mjs` : aucune différence sur 87 138 formules du dépôt et 112 991 formules tirées au hasard, 16 ms au pire.
- Chromium, `mathlive.mjs` et `mathlive.min.mjs` : 17 formules, rendu statique et champ de saisie (balisage et positions à l'écran), aucune différence, saisie après un premier rendu comprise.
- 18 niveaux : de 3,6 s à moins de 10 ms en rendu statique, de 4,7 s à moins de 20 ms dans le champ.
- Les bornes de `src/lib/questions/student-answer-safety.ts` restent : elles limitent la taille du rendu, pas ce temps.
