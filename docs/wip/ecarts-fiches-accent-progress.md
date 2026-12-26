---
title: Lot d'écarts fiches-accent (V352, L273)
date: 2026-12-26
status: en cours
---

# Lot d'écarts `fiches-accent`

## Reprendre ici

- **État** : V352 et L273 corrigés sur la branche, vérifiés ; PR à merger.
- **Prochaine action** : après le merge, barrer V352 et L273 au registre, clore le lot dans `ecarts-lots.md`, archiver ce journal.
- **En attente de David** : rien (lot sans décision).
- **Pièges** : le nom du navigateur (`test.info().project.name`) ne se lit que dans un test ou un hook ; jamais les projets WebKit en local.
- **Worktree** : `../ubumaths-wt-ecarts-fiches-accent`, branche `fix/ecarts-fiches-accent`.

## V352

« Template mis à jour » ; accents remis aussi dans les trois autres messages des mêmes pages (création, erreur de mise à jour, suppression).

## L273

- Propres à chaque navigateur : titres des fiches et templates, source des exercices, trois élèves fictifs (taille du texte, liste des fiches), notification, dossier des PDF. Le ménage n'efface que les siens.
- Élève de 2de : la question d'âge couvrait sa page ; déclaration posée au départ, retirée à la fin.
- Notification du test en « urgent », pour passer devant celles de `db:seed-riche`.
- Deux attentes échouaient par hasard (ordres tirés parmi 120, exigés tous différents) : on exige qu'ils ne soient pas tous égaux.
- Preuve : Chrome, Firefox et Android en même temps, 57 verts sur 57 (2026-12-26). WebKit non joué en local.
