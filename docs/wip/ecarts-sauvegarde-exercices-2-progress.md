---
title: Écarts — sauvegarde des exercices, suite (L244)
date: 2026-12-23
status: codé, revues puis PR
---

# Écarts : sauvegarde des exercices, suite

## Reprendre ici

- **État** : phase 0 validée (choix A) ; code, tests d'intégration et doc écrits.
- **Prochaine action** : PR, `pnpm pr:merger`, puis clore L244.
- **En attente de David** : rien.
- **Pièges** : les points du programme s'écrivent APRÈS les notions (trigger `exercise_curriculum_points_rules`) et se retirent AVANT elles (`exercise_classifications_guard_point_tags`) ; une seule notion principale par exercice (index unique) ; `source` est réécrit par la base quand il y a un sujet.
- **Worktree** : `../ubumaths-wt-ecarts-sauvegarde-exercices-2`, branche `fix/ecarts-sauvegarde-exercices-2`.

## Constat (2026-12-23)

`exportBackupJSON` ne lit ni `exercise_classifications`, ni `exercise_theme_links`, ni `exercise_curriculum_points`, et ne recopie pas `exam_paper_id`, `exam_exercise_number`, `source_type_id`. La restauration ne les écrit donc pas.

Compté en prod (lecture seule) : 487 exercices, dont 486 avec notions, thèmes et points (1379, 782 et 2087 lignes) ; 9 avec un sujet d'examen, 11 avec un type de source.

- Exercice supprimé puis restauré : il revient sans rien de tout cela.
- Exercice encore en base, « remplacer » : son rangement actuel reste, la sauvegarde n'y touche pas.

## Phase 0 (validée par David le 2026-12-23, choix A)

**Question d'accès** : qui pourra lire quoi, qu'il ne pouvait pas lire avant ? L'admin, par le fichier de sauvegarde seulement : le rangement des exercices privés du prof, dont il a déjà le contenu dans ce fichier. Personne d'autre. Pas de migration.

- **Nominal** : le fichier contient, pour chaque exercice, ses notions (la principale, l'ordre), ses thèmes, ses points du programme, son sujet d'examen avec le numéro, son type de source. Un exercice supprimé puis restauré les retrouve tous. JSON et SQL.
- **Limite** : ancien fichier, sans ces informations → l'exercice revient comme aujourd'hui, et un exercice encore en base garde son rangement.
- **Erreur** : une notion, un thème, un point ou un sujet disparu depuis, un thème archivé, ou un numéro de sujet pris par un autre exercice → l'exercice revient quand même, sans cet élément, et le compte rendu le signale (en JSON ; le fichier SQL l'écarte sans rien dire).
- **« Ignorer »** : un exercice encore en base n'est pas touché, rangement compris (inchangé).
- **« Remplacer »** (choix A) : le rangement redevient celui du fichier, ce qui a été ajouté depuis est retiré, comme les étiquettes (`syncResourceTags`).

## Revues (2026-12-23)

- **`security-auditor`** : aucun bloquant. Corrigé (trois tests, rouges avant) : une notion archivée depuis la sauvegarde annulait tout le fichier SQL et faisait tomber toutes les notions de l'exercice en JSON. Elle est maintenant écartée et signalée, ou gardée si l'exercice la porte encore.
- **`code-reviewer`** : aucun bloquant. Laissés, rares et signalés dans le compte rendu JSON : deux exercices qui ont échangé leur numéro dans un même sujet (relancer la restauration suffit) ; « remplacer » avec un fichier dont toutes les notions ont disparu (l'exercice finit sans notion).
