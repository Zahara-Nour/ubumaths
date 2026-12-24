---
title: Lot ecarts-rejouer (L249)
date: 2026-12-24
status: terminé
---

# Lot `ecarts-rejouer` : une preuve qui boucle ne gâche plus les autres

## Reprendre ici

_Mis à jour le 2026-12-24._

- **État** : lot fini, L249 clos (#4533 mergée le 2026-12-24).
- **Prochaine action** : aucune.
- **En attente de David** : rien.
- **À savoir** : V369 sort « cassée : arrêtée au délai » chaque nuit jusqu'au lot `mathast-atelier-fige`.

## Choix

- Un vitest par preuve, filtré par son nom, 2 min au plus (comme les preuves par commande).
- Au délai : SIGKILL à toute la descendance, relevée par `ps` (`processTree`, repris de la tâche de nuit).
- Délai dépassé = preuve **cassée**, jamais rouge ni verte : règle déjà en place pour les commandes.

## Vérifié

- Rejeu complet du 2026-12-24 : 3 min 04 (machine chargée) ; V369 seule cassée (« arrêtée au délai »), aucun processus restant.
- Revue, laissé tel quel : pas de budget global. La nuit coupe le rejeu à 30 min ; il faudrait une douzaine de preuves qui bouclent pour l'atteindre.
