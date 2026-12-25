---
title: Chantier classiques-2de-notion-fonction — grands classiques de « Décrire une dépendance » (2de)
date: 2026-12-25
status: en cours
---

# Chantier classiques-2de-notion-fonction — grands classiques de « Décrire une dépendance : la notion de fonction » (2de)

## Reprendre ici

- **État** : PR #4631 mergée (2026-12-25) ; fiches pas encore en base.
- **Prochaine action** : après `--publier`, contrôler la base (4 exercices en 2 variantes, brouillons) et les PDF (`regen-depuis-base.ts`), puis clore le lot (ids dans `fiches-exercices.md` § 1).
- **En attente de David** : `pnpm classiques:creer data/fiches/classiques-2de-notion-fonction --publier`, depuis le dépôt principal.
- **Pièges** : le chapitre vient avant « variations » (ni « croissante » ni « maximum »), avant la formule de la distance, avant le sinus d'un angle obtus ;
  un seul script commun, ne pas le modifier ; `fiche:verifier` depuis le worktree : `PYTHON_FICHES=<dépôt principal>/scripts/fiches/.venv/bin/python` ; ne jamais
  `git add -f` un dossier entier (PDF et PNG).
- **Worktree** : aucun (retiré après le merge) ; la suite se fait depuis le dépôt principal.

## Décisions

- Contenu : [liste de 2de](classiques-liste-2de.md), en entier, sans ajout : trois classiques, un sujet « Au-delà ».
- La cycloïde : note hors programme, sans point ; une seule section « Au-delà du programme ».
- Notion Généralités sur les fonctions → titre composé attendu « Généralités sur les fonctions · … » (la simulation le confirme).

## Relevé en base (prod, 2026-12-25)

- Aucun des quatre sujets n'existe ; rien à marquer. Voisins à ne pas refaire : « Le remplissage d'une cuve (évaluation 2, sujet A) » `7b605dcd`,
  « Le prix d'une course en taxi » `901e7249`, « Deux tarifs de cinéma » `532e9d5f`, « La vidange d'un réservoir » `28199b4f`.

## Découpage

- [x] Conventions, plan, rangement
- [x] Rédaction « Grands classiques » (3 exercices, 3 variantes autonomes), pages relues
- [x] Rédaction « Pour aller plus loin » (1 exercice, 1 variante autonome), pages relues
- [x] Simulation, essai local
- [x] PR mergée (#4631)
- [ ] `--publier` par David, contrôle en base et PDF

## Vérifications

- `assert_all.py` : 298 assertions (classiques), 1649 (cycloïde) ; `check:ubumark` 0 problème ; `fiche:verifier` sans débord.
- Rangement : un point exige son nœud (ou la notion parente) sur l'exercice ; la simulation a fait ajouter Thalès, équations affines,
  ensemble de définition et disjonction de cas.
- Chapeau d'angle décalé dans la police des corrigés : V380, déjà au registre.
