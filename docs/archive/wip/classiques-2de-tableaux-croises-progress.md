---
title: Chantier classiques-2de-tableaux-croises — grands classiques de « Croiser deux caractères » (2de)
date: 2026-12-25
status: clos le 2026-12-25
---

# Chantier classiques-2de-tableaux-croises — grands classiques de « Croiser deux caractères : les tableaux croisés » (2de)

## Reprendre ici

- **État** : clos. #4643 mergée, deux fiches écrites en prod en brouillon le 2026-12-25 : « Tableaux croisés · Grands classiques » `f090d27c` (2 sections, 3 ex.) et « Tableaux croisés · Pour aller plus loin » `6d1cd044` (1 section, 1 ex.). 12 PDF régénérés depuis la base, sans débord.
- **Prochaine action** : aucune.
- **En attente de David** : relire et publier les deux brouillons.
- **Pièges** : un seul script commun, ne pas le modifier ; `fiche:verifier` depuis le worktree :
  `PYTHON_FICHES=<dépôt principal>/scripts/fiches/.venv/bin/python` ; ne jamais `git add -f` un dossier entier (PDF et PNG) ; `--publier` : David seul.
- **PDF depuis la base** : `compile-prod.mjs` demande `--polices-corrige`, sinon les corrigés échouent (« current font does not support math »).
- **Worktree** : retiré après le merge ; la suite se fait depuis le dépôt principal.

## Décisions

- Contenu : [liste de 2de](../../wip/classiques-liste-2de.md), en entier, sans ajout : trois classiques, un sujet « Au-delà » (χ²).
- Ordre : Titanic, Semmelweis, puis Berkeley, le plus difficile. Test du χ² : note hors programme, sans point.

## Relevé en base (prod, 2026-12-25)

- Aucun des quatre sujets n'existe ; rien à marquer. Voisins : « Statistiques — série 2 » `d2006a22`, « Probabilités — série 1 » `aaa21e95`.

## Découpage

- [x] Conventions, plan, rangement
- [x] Rédaction « Grands classiques » (3 exercices, 3 variantes autonomes), pages relues
- [x] Rédaction « Pour aller plus loin » (1 exercice, 1 variante autonome), pages relues
- [x] Simulation, essai local
- [x] PR mergée (#4643)
- [x] `--publier` par David, contrôle en base et PDF

## Vérifications (2026-12-25)

- `assert_all.py` : 2872 assertions (classiques), 342 (plus loin) ; `check:ubumark` : 1606 et 898 formules, 0 problème ; `fiche:verifier` : 8 PDF, 0 débord.
- Toutes les pages relues, français et anglais. Pas vu : l'affichage à l'écran des « Grands classiques » dans l'application.
- Fractions petites dans les calculs alignés sur « ≈ » : défaut connu du générateur, V405.

## Écarts au plan (acceptés)

- C01 : seul le tableau des femmes est donné, celui des hommes se déduit. Les 30 enfants rescapés de 1re et de 2e classe sont attribués aux rapports d'enquête (une fillette de 1re classe est en réalité morte).
- C02 : la phrase à discuter dit « plus de 90 % », pour ne pas donner les réponses.
- C03 : fractions gardées en question 4 (les pourcentages arrondis du plan donnaient 44.6 et 30.3) ; x multiple de 5, donc paradoxe de 5 à 60.
- P01 : l'énoncé donne les seuils 1, 2, 3.84 et 6.63, et ne donne ni 2.02 ni 0.55, qui sont des réponses.

## Pour la relecture de David

- Énoncé du χ² long (environ deux pages par version) : l'outil y est expliqué en entier.
- Le plus difficile : C03 question 5 c), cas général avec quatre fréquences en lettres.
