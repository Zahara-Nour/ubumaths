---
title: Chantier classiques-2de-multiples-diviseurs — grands classiques d'arithmétique (2de)
date: 2026-12-25
status: clos le 2026-12-25
---

# Chantier classiques-2de-multiples-diviseurs — grands classiques d'arithmétique (2de)

## Reprendre ici

- **État** : clos. #4625 mergée, fiches écrites en prod en brouillon le 2026-12-25 : « Grands classiques » `51939327` (2 sections, 7 exercices), « Pour aller plus loin » `a20326b1` (1 section, 3 exercices). 12 PDF régénérés depuis la base, sans débord.
- **Prochaine action** : aucune.
- **En attente de David** : relire et publier les brouillons (longueur des guidées C01 et C03 ; difficulté de C03 autonome, question 4 b).
- **Pièges** : ni PGCD, ni congruence, ni liste Python dans « Grands classiques » ; un seul script commun, ne pas le modifier ;
  `fiche:verifier` depuis le worktree : `PYTHON_FICHES=<dépôt principal>/scripts/fiches/.venv/bin/python` ; ne jamais `git add -f` un dossier entier (PDF et PNG) ;
  `fiche:verifier` de `classiques/` finit en échec sur « mots découpés : a b c d | a b b a » : fausse alerte (chiffres surlignés).
- **Worktree** : retiré. Défauts d'outillage au registre : L271, C72.

## Décisions

- Contenu : [liste de 2de](../../wip/classiques-liste-2de.md), en entier, sans ajout : sept classiques, trois sujets « Au-delà ».
- PGCD, congruences, chiffrement : au programme de maths expertes, pas de 1re → note, sans point ; une seule section « Au-delà du programme ».
- Notions Divisibilité et Nombres premiers → titre composé attendu « Arithmétique · … » (confirmé par la simulation).
- Code-barres au chiffre effacé : 210x463052182 au lieu du code de la question 1, qui donnait la réponse.

## Relevé en base (prod, 2026-12-25)

- Aucun des dix sujets n'existe (titres et énoncés). À marquer : « Triangles rectangles presque isocèles » `250f7564`.

## Découpage

- [x] Conventions, plan, rangement
- [x] Rédaction « Grands classiques » (7 exercices, 7 variantes autonomes), pages relues
- [x] Rédaction « Pour aller plus loin » (3 exercices, 3 variantes autonomes), pages relues
- [x] Simulation, essai local
- [x] PR mergée
- [x] `--publier` par David, contrôle en base et PDF
