---
title: Lot ecarts-rejouer (L249)
date: 2026-12-24
status: en cours
---

# Lot `ecarts-rejouer` : une preuve qui boucle ne gâche plus les autres

## Reprendre ici

_Mis à jour le 2026-12-24._

- **État** : L249 confirmé dans le code (un seul vitest pour toutes les preuves ; le délai ne tuait que `pnpm`), correctif en cours.
- **Prochaine action** : tests, revue `code-reviewer`, PR, puis clore L249 et le lot.
- **En attente de David** : rien.
- **Pièges en cours** : V369 (`mathast-atelier-fige`) fait toujours boucler la preuve V86 ; elle doit sortir « cassée : délai dépassé », seule.
- **Worktree / branche** : `ubumaths-wt-ecarts-ecarts-rejouer` · `fix/ecarts-ecarts-rejouer`.

## Choix

- Un vitest par preuve, filtré par son nom, 2 min au plus (comme les preuves par commande).
- Au délai : SIGKILL à toute la descendance, relevée par `ps` (`processTree`, repris de la tâche de nuit).
- Délai dépassé = preuve **cassée**, jamais rouge ni verte : règle déjà en place pour les commandes.
