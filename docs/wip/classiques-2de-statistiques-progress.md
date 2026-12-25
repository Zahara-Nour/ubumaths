---
title: Chantier classiques-2de-statistiques — grands classiques de « Comparer deux séries » (2de)
date: 2026-12-25
status: mergée, publication en attente
---

# Chantier classiques-2de-statistiques — grands classiques de « Comparer deux séries : moyenne, médiane, dispersion » (2de)

## Reprendre ici

- **État** : #4644 mergée le 2026-12-25 ; fiche « Indicateurs · Grands classiques » (2 sections, 5 exercices) pas encore écrite en prod.
- **Prochaine action** : après `--publier`, contrôle en base (5 exercices, 2 sections, brouillon), PDF par `regen-depuis-base.ts`, ligne dans `fiches-exercices.md` § 1, lot « fait », journal archivé.
- **En attente de David** : `! pnpm classiques:creer data/fiches/classiques-2de-statistiques --publier`, depuis le dépôt principal.
- **Pièges** : un seul script commun, ne pas le modifier ; `fiche:verifier` depuis le worktree : `PYTHON_FICHES=<dépôt principal>/scripts/fiches/.venv/bin/python` ;
  ne jamais `git add -f` un dossier entier (PDF et PNG) ; `--publier` : David seul.
- **Worktree** : retiré ; la suite se fait depuis le dépôt principal.

## Décisions

- Contenu : [liste de 2de](classiques-liste-2de.md), en entier, sans ajout : cinq classiques, **aucun « Pour aller plus loin »**, donc une seule fiche.
- L'arrêt de bus passe avant Anscombe dans la fiche (même section, du plus simple au plus long) : seul l'ordre change.

## Relevé en base (prod, 2026-12-25)

- Aucun des cinq sujets n'existe ; rien à marquer. Voisins à ne pas refaire : « Statistiques — séries 1 et 2 » `3f39ad96` et `d2006a22`, « La moyenne géométrique ne
  dépasse jamais la moyenne arithmétique » `79e349cd`.

## Découpage

- [x] Conventions, plan, rangement
- [x] Rédaction (5 exercices, 5 variantes autonomes), pages relues
- [x] Simulation, essai local
- [x] PR mergée (#4644)
- [ ] `--publier` par David, contrôle en base et PDF

## Vérifications (2026-12-25)

- `assert_all.py` : 2 422 assertions ; `check:ubumark` : 2 872 formules, 0 problème ; `fiche:verifier` : 4 PDF, 0 débord (énoncé 7 p., corrigé 17 p.).
- Toutes les pages relues, français et anglais. Simulation sur la prod et essai local réussis. Pas vu : l'affichage à l'écran dans l'application.

## Écarts au plan (acceptés)

- C03 : graphiques en bloc `figure` (`courbe` oblige à nommer chaque point, `nuage` ne fixe pas ses axes) ; séries nommées P et Q, car a et b servent à av + b ; l'autonome demande
  aussi les indicateurs des abscisses restantes (8.6 et 3.04 pour III).
- C05 : nombre d'amis noté k, car D est une personne ; tableau « nombre de fois citée » ajouté.
- C02 : maisons nommées A à E ; S(4) = 138 ajouté pour comparer avec S(6) = 118.
- C04 : « la personne qui a 12 points », énoncé neutre.

## Pour la relecture de David

- Versions guidées longues : C01 (24 sous-questions), C02 et C05 (22 chacun). Les plus difficiles : C05 question 4 (M = m + s²/m) et C02 question 3 (les paires de maisons).
