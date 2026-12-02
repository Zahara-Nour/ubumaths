---
title: Lot d'outils fraction-signe (outil n° 113)
date: 2026-12-02
status: outil 113 livré (#3595), exception en ligne retirée
---

# Lot `fraction-signe`

## Reprendre ici

_Mis à jour le 2026-12-02, après #3595._

- **État** : outil 113 livré (#3595) ; petite PR qui retire l'exception `-12/5` en ligne (branche `fix/outil-fraction-signe-en-ligne`)
- **Prochaine action** : merger cette PR, puis ligne 113 au § 4 d'`outils-manquants.md`, lot `fait`, journal archivé
- **En attente de David** : rien
- **Pièges en cours** : aucun
- **Worktree / branche** : `../ubumaths-wt-outil-fraction-signe`, `fix/outil-fraction-signe-en-ligne`

## 1. Outil 113 : fraction irréductible, signe devant, décimal refusé (2026-12-02)

Ligne d'`outils-manquants.md` § 1 ; origine : revue du lot `automatismes-lycee-geometrie` (journal
archivé § 6), modèles 2-249 `a692569a` v8 et 5-047 `d4f38d30` v6.

Sonde du 2026-12-02 (`judgeRequiredForm`), outil toujours manquant :

| Réponse          | `exactReduced`   | `fraction`                                   |
| ---------------- | ---------------- | -------------------------------------------- |
| `-\frac{12}{5}`  | juste            | **refusé** (signe devant = pas une division) |
| `\frac{-12}{5}`  | juste            | juste                                        |
| `\frac{12}{-5}`  | refusé (calcul)  | juste                                        |
| `-2{,}4`         | **juste**        | refusé                                       |
| `-\frac{24}{10}` | refusé (réduire) | refusé                                       |
| `-2-\frac{2}{5}` | refusé (calcul)  | refusé                                       |

Aucune des deux ne fait « fraction irréductible, quel que soit le signe, décimal refusé ».

Proposition (phase 0) : nouvelle forme exigée `reducedFraction`, éditeur « Fraction irréductible »,
fichier `questions/reduced-fraction-form.ts` ; `fraction` et `exactReduced` inchangées. Les modèles
2-249 v8 et 5-047 v6 ne font pas partie du lot (règle de la skill).

Questions posées à David : voir le message du 2026-12-02 (signe au dénominateur, entier, parenthèses,
message du décimal).

Réponse de David (2026-12-02) : « je te suis », sur les quatre propositions (Q1 signe au numérateur juste,
Q2 signe au dénominateur ½ point, Q3 entier juste / n sur 1 refusé, Q4 parenthèses ½ point). Bascule de
2-249 v8 et 5-047 v6 : sans réponse, donc hors du lot.

## 2. Code et revue (2026-12-02)

- `questions/reduced-fraction-form.ts` (`analyzeReducedFraction`), `reducedFraction` dans `RequiredForm`,
  schémas Zod, éditeur (« Fraction irréductible (−12/5 ; décimal refusé) »), juge.
- Piège : la remarque cosmétique `reducedFractions` jugeait `\frac{-12}{5}` « peut être simplifiée » (½
  point, déjà le cas avec `exactReduced`) → coupée pour cette forme dans `requiredFormCosmetics`.
- Revue `code-reviewer` (Opus) : 0 bloquant. Corrigé : `−0` et `10^3` → calcul, phrase de repli
  neutre, `requiredFormVerdict` passe par le juge (verdict `acceptable` du signe), tests à deux cases.
- **Question ouverte** : `-12 ÷ 5` et `12 : 5` sont acceptés (même nœud que la fraction ; déjà le cas
  avec `fraction` et `exactReduced`). Proposition : les refuser (« Il reste un calcul à faire. »),
  garder `-12/5`.
- Écran : `pnpm voir` s'arrête à l'écran d'accès administration, Claude dans Chrome a lâché ; ligne
  dans `verifications-manuelles.md` pour la liste de l'éditeur.

Réponse de David (2026-12-02), après la revue :

- « "−12/5, ou −12 au numérateur" devrait avoir le même traitement que "12 sur -5" » → signe juste
  devant la barre seulement ; au numérateur ½ point (Q1 révisée). `-12/5` tapé en ligne reste juste :
  le parseur met le signe sur 12, mais à l'écran il est devant toute l'écriture (mon choix, à dire).
- `÷` / `:` : « je suis d'accord » → refusés, « Il reste un calcul à faire. ».

## 3. Après #3595 (2026-12-02)

- #3595 mergée le 2026-12-02.
- David : « comment l'élève peut écrire avec une barre oblique : -12/5 ???? » → il ne peut pas : le clavier
  de maths fait une fraction empilée de `/` (le signe tapé avant reste devant la barre). L'exception
  « `-12/5` en ligne juste » ne servait à rien ; David : « oui » pour la retirer. `-12/5` en ligne
  (signe lu sur 12) a maintenant ½ point, comme le signe au numérateur.
