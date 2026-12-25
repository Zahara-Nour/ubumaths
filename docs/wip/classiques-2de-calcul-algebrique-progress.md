---
title: Chantier classiques-2de-calcul-algebrique — grands classiques de « Choisir la bonne écriture » (2de)
date: 2026-12-25
status: en cours
---

# Chantier classiques-2de-calcul-algebrique — grands classiques de « Choisir la bonne écriture : le calcul algébrique » (2de)

## Reprendre ici

- **État** : « Calcul littéral · Grands classiques » rédigée, vérifiée et relue (8 exercices, 8 variantes autonomes, deux langues) ; simulation et essai local réussis ; PR ouverte.
- **Prochaine action** : après le merge et `git pull`, `--publier` par David, puis contrôle en base, PDF, tableau des lots, archive.
- **En attente de David** : `! pnpm classiques:creer data/fiches/classiques-2de-calcul-algebrique --publier`, depuis le dépôt principal.
- **Pièges** : un seul script commun, ne pas le modifier ; `fiche:verifier` depuis le worktree : `PYTHON_FICHES=<dépôt principal>/scripts/fiches/.venv/bin/python` ;
  ne jamais `git add -f` un dossier entier (PDF et PNG) ; `--publier` : David seul.
- **Worktree** : `../ubumaths-wt-classiques-2de-calcul-algebrique`, branche `feat/classiques-2de-calcul-algebrique`.

## Décisions

- Contenu : [liste de 2de](classiques-liste-2de.md), en entier, sans ajout : huit classiques. La liste n'a aucun sujet « Pour aller plus loin » : pas de seconde fiche.
- Notion « Calcul littéral » seule → titre composé « Calcul littéral · Grands classiques » (confirmé par la simulation).

## Relevé en base (prod, 2026-12-25)

- Aucun des huit sujets n'existe (titres et énoncés) ; rien à marquer. Voisins à ne pas refaire : « Construire √a à la règle et au compas », « L'inégalité des moyennes pour n nombres » (Tle).

## Découpage

- [x] Conventions, plan, rangement
- [x] Rédaction, 64 pages relues (énoncé et corrigé, deux langues)
- [x] Simulation, essai local
- [ ] PR mergée
- [ ] `--publier` par David, contrôle en base et PDF

## Pour la relecture de David

Questions longues ou difficiles, qu'on peut rendre facultatives :

- Identité de Sophie Germain, guidée 5) b) et 5) c), autonome 3) b) : n⁴ + 4ⁿ jamais premier.
- Somme qui se simplifie, guidée : dense ; la question 6 peut être facultative.
- Pythagore par des aires, guidée : longue (trois démonstrations).
- Moyennes, guidée 6) b) : multiplier deux égalités membre à membre.
- Découpage du cube, guidée 6) c) : développer ((n − 2) + 2)³.

## Défaut d'outil relevé

- `\widehat{BEC}` décalé vers la gauche dans le PDF des corrigés (police manuscrite) : reproduit sur une copie, inscrit au registre des écarts. Contourné ici par « l'angle BEC ».
