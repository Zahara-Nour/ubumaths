---
title: Lot d'écarts « rangement-et-test-instable »
date: 2026-12-30
status: en cours
---

# Lot `rangement-et-test-instable` (L282, L283, L284, L286)

## Reprendre ici

_Mis à jour le 2026-12-30, avant la PR._

- **État** : les quatre écarts sont corrigés sur la branche, tests verts.
- **Prochaine action** : PR, CI, merge ; puis barrer L282, L283, L284, L286 au registre, `fait` dans
  `ecarts-lots.md`, archiver ce journal.
- **En attente de David** : rien.
- **Pièges en cours** : la preuve de L284 au registre cherche « courbe-scene » dans la sonde.
- **Worktree / branche** : `ubumaths-wt-ecarts-rangement-et-test-instable`, `fix/ecarts-rangement-et-test-instable`.

## Ce qui a été trouvé et fait

- **L282** (rollback de rangement refusé en entier) : reproduit sur Postgres. Un modèle qui a reçu un
  tag à la main depuis la migration garde son nœud et tous ses tags, les autres sont défaits (même
  règle que le modèle déplacé, L245). Vaut pour les migrations générées à partir de maintenant ;
  celles déjà écrites gardent leur ancien bloc.
- **L283** (dépassement de 5 s) : le registre disait « premier test », c'était le troisième. Cause :
  la route écrit les statistiques de séance au client service, que ces tests ne simulaient pas ;
  chaque test appelait vraiment `placeholder.supabase.co` en CI, et la base locale en local. Double
  ajouté aux quatre fichiers du dossier : plus aucun appel réseau (mesuré, `fetch` coupé).
- **L284** (sonde des courbes) : la sonde lit aussi les avertissements du dessin
  (`scripts/lib/problemes-courbes.ts`, testé).
- **L286** (bouton « Charger » absent) : `choose()` attend la confirmation au lieu de 50 ms fixes.
  Preuve : lecture du fichier ralentie à 300 ms, l'ancien test donne l'erreur de la CI, le nouveau passe.
