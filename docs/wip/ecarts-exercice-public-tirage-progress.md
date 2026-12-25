---
title: Lot ecarts-exercice-public-tirage (V377)
date: 2026-12-25
status: corrigé, PR ouverte
---

# Lot ecarts-exercice-public-tirage — « Nouveau problème » sans effet (V377)

## Reprendre ici

_Mis à jour le 2026-12-25._

- **État** : corrigé et vérifié à l'écran (base locale) ; PR ouverte.
- **Prochaine action** : CI verte → merge, puis clore le lot (registre, `ecarts-lots.md`, archive).
- **En attente de David** : rien. Tranché le 2026-12-25 : « je suis tes recos » (« Régénérer » seul).
- **Pièges** : `ExerciseDisplay` sert aussi à la page élève `/dashboard/student/exercises/[id]`, sans graine
  imposée : « Nouveau problème » y marche et doit y rester. `ecarts-fiches-variables-2` (PR 2 à venir)
  ne touche plus ces boutons.
- **Worktree** : `../ubumaths-wt-ecarts-exercice-public-tirage`, branche `fix/ecarts-exercice-public-tirage`.

## Constat

- `/exercice/[slug]` passe `seed={currentSeed}` à `ExerciseDisplay` ; `generateInstance` garde toujours
  cette graine : un clic sur « Nouveau problème » refait le même tirage.
- « Régénérer » change `currentSeed` et l'adresse : l'énoncé, le lien copié, le PDF et le tuteur suivent.

## Comportements (validés par David le 2026-12-25)

- **Nominal** : page publique, exercice à valeurs tirées → un seul bouton, « Régénérer ».
- **Limite** : page élève (aucune graine imposée) → « Nouveau problème » reste, inchangé.
- **Limite** : exercice sans valeurs tirées → aucun des deux boutons, inchangé.

Écarté : garder les deux boutons, « Nouveau problème » faisant alors la même chose que « Régénérer ».
