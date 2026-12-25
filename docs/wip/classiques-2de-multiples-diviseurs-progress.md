# Chantier classiques-2de-multiples-diviseurs — grands classiques d'arithmétique (2de)

## Reprendre ici

- **État** : conventions, plan et rangement écrits ; « Pour aller plus loin » rédigée, 32 pages relues ; « Grands classiques » en rédaction (agent `pedagogy-expert`).
- **Prochaine action** : relire les écarts des agents, `pnpm fiche:verifier`, relire chaque page, simulation, essai local, PR.
- **En attente de David** : rien.
- **Pièges** : ni PGCD, ni congruence, ni liste Python dans « Grands classiques » ; un seul script commun, ne pas le modifier ;
  `fiche:verifier` depuis le worktree : `PYTHON_FICHES=<dépôt principal>/scripts/fiches/.venv/bin/python` ; ne jamais `git add -f` un dossier entier (PDF et PNG).
- **Worktree** : `../ubumaths-wt-classiques-2de-multiples-diviseurs`, branche `feat/classiques-2de-multiples-diviseurs`.

## Décisions

- Contenu : [liste de 2de](classiques-liste-2de.md), en entier, sans ajout : sept classiques, trois sujets « Au-delà ».
- PGCD, congruences, chiffrement : au programme de maths expertes, pas de 1re → note, sans point ; une seule section « Au-delà du programme ».
- Notions Divisibilité et Nombres premiers → titre composé attendu « Arithmétique · … » (à confirmer par la simulation).

## Relevé en base (prod, 2026-12-25)

- Aucun des dix sujets n'existe (titres et énoncés). À marquer : « Triangles rectangles presque isocèles » `250f7564`.

## Découpage

- [x] Conventions, plan, rangement
- [ ] Rédaction « Grands classiques » (7 exercices, 7 variantes autonomes), pages relues
- [x] Rédaction « Pour aller plus loin » (3 exercices, 3 variantes autonomes), pages relues
- [ ] Simulation, essai local
- [ ] PR mergée
- [ ] `--publier` par David, contrôle en base et PDF
