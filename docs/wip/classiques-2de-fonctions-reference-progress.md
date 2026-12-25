---
title: Chantier classiques-2de-fonctions-reference — grands classiques de « Se faire un répertoire de courbes » (2de)
date: 2026-12-25
status: en cours
---

# Chantier classiques-2de-fonctions-reference — grands classiques de « Se faire un répertoire de courbes : les fonctions de référence » (2de)

## Reprendre ici

- **État** : fiche écrite (6 exercices, guidés et autonomes, FR et EN), vérifiée, pages relues, simulation et essai local réussis ; PR ouverte.
- **Prochaine action** : merger la PR, puis donner à David la commande `--publier`, contrôler en base, PDF, clôture du lot.
- **En attente de David** : après le merge, `! pnpm classiques:creer data/fiches/classiques-2de-fonctions-reference --publier`.
- **Pièges** : le chapitre vient avant « tableaux de signes », « vecteurs » (pas de formule de la distance) ; la vitesse à un instant est réservée à
  `2de-variations` ; un seul script commun, ne pas le modifier ; `fiche:verifier` depuis le worktree :
  `PYTHON_FICHES=<dépôt principal>/scripts/fiches/.venv/bin/python` ; ne jamais `git add -f` un dossier entier (PDF et PNG).
- **Worktree** : `../ubumaths-wt-classiques-2de-fonctions-reference`, branche `feat/classiques-2de-fonctions-reference`.

## Décisions

- Contenu : [liste de 2de](classiques-liste-2de.md), en entier, sans ajout : six classiques, **aucun « Pour aller plus loin »**, donc une seule fiche.
- Quatre notions (carré, inverse, racine carrée, cube) → titre composé attendu « Fonctions · Grands classiques » (la simulation le confirme).

## Relevé en base (prod, 2026-12-25)

- Aucun des six sujets n'existe ; rien à marquer. Voisins à ne pas refaire : « Encadrer un carré » `31aa21df`, « Antécédents : carré, inverse,
  produit nul » `6a9ff764`, « Équations et inéquations avec un carré » `e4e6e667`.

## Découpage

- [x] Conventions, plan, rangement
- [x] Rédaction (6 exercices, 6 variantes autonomes), pages relues
- [x] Simulation, essai local
- [ ] PR mergée
- [ ] `--publier` par David, contrôle en base et PDF

## Vérifications (2026-12-25)

- `assert_all.py` : 837 assertions ; `check:ubumark` : 3334 formules, 0 problème ; `fiche:verifier` : 4 PDF, 0 débord (énoncé 8 p., corrigé 14 p.).
- Toutes les pages relues, français et anglais. Pas vu : l'affichage à l'écran dans l'application.

## Écarts au plan (acceptés)

- C01 : fenêtre du graphique coupée à y = 4. C02 : schéma du phare ajouté au corrigé.
- C03 : rapport des durées Lune / Terre par les carrés. C04 et C05 : tableaux coupés en deux (largeur de colonne).
- C06 : droite nommée d, sommets E et F ; argument « √x et x du même côté de 1 » ajouté ; piste donnée dans la version autonome.
