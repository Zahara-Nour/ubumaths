---
title: Chantier classiques-2de-calcul-algebrique — grands classiques de « Choisir la bonne écriture » (2de)
date: 2026-12-25
status: en cours
---

# Chantier classiques-2de-calcul-algebrique — grands classiques de « Choisir la bonne écriture : le calcul algébrique » (2de)

## Reprendre ici

- **État** : conventions, plan et rangement écrits ; rédaction de « Grands classiques » à faire (8 exercices, 8 variantes autonomes).
- **Prochaine action** : agent `pedagogy-expert` (Opus) sur `data/fiches/classiques-2de-calcul-algebrique/classiques/`, puis `fiche:verifier`, simulation, `--essai-local`, PR.
- **En attente de David** : rien.
- **Pièges** : un seul script commun, ne pas le modifier ; `fiche:verifier` depuis le worktree : `PYTHON_FICHES=<dépôt principal>/scripts/fiches/.venv/bin/python` ;
  ne jamais `git add -f` un dossier entier (PDF et PNG) ; `--publier` : David seul.
- **Worktree** : `../ubumaths-wt-classiques-2de-calcul-algebrique`, branche `feat/classiques-2de-calcul-algebrique`.

## Décisions

- Contenu : [liste de 2de](classiques-liste-2de.md), en entier, sans ajout : huit classiques. La liste n'a aucun sujet « Pour aller plus loin » : pas de seconde fiche.
- Notion « Calcul littéral » seule → titre composé attendu « Calcul littéral · Grands classiques ».

## Relevé en base (prod, 2026-12-25)

- Aucun des huit sujets n'existe (titres et énoncés) ; rien à marquer. Voisins à ne pas refaire : « Construire √a à la règle et au compas », « L'inégalité des moyennes pour n nombres » (Tle).

## Découpage

- [x] Conventions, plan, rangement
- [ ] Rédaction, pages relues
- [ ] Simulation, essai local
- [ ] PR mergée
- [ ] `--publier` par David, contrôle en base et PDF
