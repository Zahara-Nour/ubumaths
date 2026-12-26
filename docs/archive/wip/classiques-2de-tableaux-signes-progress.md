---
title: Chantier classiques-2de-tableaux-signes — grands classiques des tableaux de signes (2de)
date: 2026-12-25
status: clos le 2026-12-25
---

# Chantier classiques-2de-tableaux-signes — grands classiques de « Résoudre en étudiant le signe » (2de)

## Reprendre ici

- **État** : clos. #4633 mergée, fiches écrites en prod en brouillon le 2026-12-25 : « Grands classiques » `fd0864dc` (1 section, 2 exercices), « Pour aller plus loin » `e5cd1e8e` (1 section, 1 exercice). 12 PDF régénérés depuis la base, sans débord.
- **Prochaine action** : aucune.
- **En attente de David** : relire et publier les brouillons (passages difficiles : « Pour la relecture de David »).
- **Pièges** : une seule notion (« Inéquations : produit et quotient ») ; ni discriminant ni parabole générale en 2de ; un seul script commun, ne pas le
  modifier ; `fiche:verifier` : `PYTHON_FICHES=<dépôt principal>/scripts/fiches/.venv/bin/python` ; ne jamais `git add -f` un dossier entier (PDF, PNG).
- **Worktree** : retiré.

## Décisions

- Contenu : [liste de 2de](../../wip/classiques-liste-2de.md), en entier, sans ajout : deux classiques, un sujet « Vers la 1re ».
- L'erreur classique passe avant « un nombre plus son inverse » : elle installe la méthode (différence, puis tableau).
- « Le signe d'un trinôme » : points de 1re spé et `explique` (la forme canonique est construite dans l'énoncé).

## Relevé en base (prod, 2026-12-25)

- Aucun des trois sujets n'existe (titres et énoncés) ; rien à marquer. Voisins techniques : « Étudier le signe d'une expression » `d483e500`,
  « Tableau de signes » `96ea61c1`, « Équations et inéquations avec un carré » `e4e6e667`.

## Découpage

- [x] Conventions, plan, rangement
- [x] Rédaction « Grands classiques » (2 exercices, 2 variantes autonomes), pages relues
- [x] Rédaction « Pour aller plus loin » (1 exercice, 1 variante autonome), pages relues
- [x] Simulation, essai local
- [x] PR mergée (#4633)
- [x] `--publier` par David, contrôle en base et PDF

## Pour la relecture de David

Passages longs ou difficiles, qu'on peut rendre facultatifs :

- Le signe d'un trinôme, guidée 5) c) et d), autonome 2) b) : preuve avec b et c, « si et seulement si b² − 4c < 0 ».
- Un nombre plus son inverse, guidée 6) c) : reconnaitre S(a/b) dans la balance.
- L'erreur classique, guidée 5) d) : justifier x² + 1 > 0, puis résoudre x² ≤ 1.

## Défaut d'outil relevé

- PDF : dans un tableau de signes, l'étiquette d'une ligne « quotient » (fraction) s'imprime très petite, `\dfrac` compris. Au registre : V409.
