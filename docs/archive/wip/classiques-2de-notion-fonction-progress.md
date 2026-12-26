---
title: Chantier classiques-2de-notion-fonction — grands classiques de « Décrire une dépendance » (2de)
date: 2026-12-25
status: clos le 2026-12-25
---

# Chantier classiques-2de-notion-fonction — grands classiques de « Décrire une dépendance : la notion de fonction » (2de)

## Reprendre ici

- **État** : clos. #4631 mergée, fiches écrites en prod en brouillon le 2026-12-25 : « Grands classiques » `98c76de5` (2 sections, 3 exercices), « Pour aller plus loin » `b0704024` (1 section, 1 exercice). 12 PDF régénérés depuis la base, sans débord.
- **Prochaine action** : aucune.
- **En attente de David** : relire et publier les brouillons.
- **Pièges** : le chapitre vient avant « variations » (ni « croissante » ni « maximum »), avant la formule de la distance, avant le sinus d'un angle obtus ;
  un seul script commun, ne pas le modifier ; `fiche:verifier` depuis le worktree : `PYTHON_FICHES=<dépôt principal>/scripts/fiches/.venv/bin/python` ; ne jamais
  `git add -f` un dossier entier (PDF et PNG).
- **Worktree** : retiré.

## Décisions

- Contenu : [liste de 2de](../../wip/classiques-liste-2de.md), en entier, sans ajout : trois classiques, un sujet « Au-delà ».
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
- [x] `--publier` par David, contrôle en base et PDF

## Vérifications

- `assert_all.py` : 298 assertions (classiques), 1649 (cycloïde) ; `check:ubumark` 0 problème ; `fiche:verifier` sans débord.
- Rangement : un point exige son nœud (ou la notion parente) sur l'exercice ; la simulation a fait ajouter Thalès, équations affines,
  ensemble de définition et disjonction de cas.
- Chapeau d'angle décalé dans la police des corrigés : V380, déjà au registre.
