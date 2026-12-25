---
title: Chantier classiques-tcomp-suites — grands classiques des suites (Terminale complémentaires)
date: 2026-12-25
status: en cours
---

# Chantier classiques-tcomp-suites — grands classiques de « Suivre une évolution jusqu'à l'équilibre » (Tle comp.)

## Reprendre ici

_Mis à jour le 2026-12-25._

- **État** : deux fiches rédigées et relues page par page (français et anglais), simulation sur la prod et essai local réussis ;
  #4646 mergée. Pas encore écrites en prod.
- **Prochaine action** : après la commande de David, contrôler en base et régénérer les PDF
  (`scripts/fiches/regen-depuis-base.ts`), puis clore le lot dans [classiques-lots.md](classiques-lots.md).
- **En attente de David** : depuis le dépôt principal, `! pnpm classiques:creer data/fiches/classiques-tcomp-suites --publier`.
- **Pièges** : ni récurrence ni logarithme (hors programme, ou chapitre suivant) ; `fiche:verifier` depuis le worktree :
  `PYTHON_FICHES=<dépôt principal>/scripts/fiches/.venv/bin/python` ; ne jamais `git add -f` un dossier entier (PDF et PNG).
- **Worktree** : retiré ; la suite se fait dans le dépôt principal (doc seule).

## Décisions

- Contenu : [liste de Tle comp.](classiques-liste-tcomp.md), en entier, sans ajout : quatre classiques, un « Vers le supérieur ».
- Les chaînes de Markov sont au programme de Terminale expertes : points TEXP, et l'énoncé explique toute la notion.
- « Lynx et lièvres » : suites au mois (cycle d'environ dix ans et demi) ; le modèle différentiel existe déjà en Tle spé.

## Relevé en base (prod, 2026-12-25)

- Aucun des cinq sujets n'existe. Voisin : « Proies et prédateurs » `3bd789ad` (Tle spé, équations différentielles). Rien à marquer.

## Découpage

- [x] Conventions, plan, rangement
- [x] Rédaction « Grands classiques » (4 exercices, 4 variantes autonomes), pages relues
- [x] Rédaction « Pour aller plus loin » (1 exercice, 1 variante autonome), pages relues
- [x] Simulation, essai local
- [x] PR mergée (#4646)
- [ ] `--publier` par David, contrôle en base et PDF

## À regarder à la relecture (David)

- « Le marché en toile d'araignée » et « Ville et campagne » guidés sont les plus longs (6 questions, environ 45 minutes). À couper
  d'abord : question 6) b) du premier, 5) b) du second.
- « Toile d'araignée » : l'encadrement donné en 4) c) laisse deviner v_0 = -10, et la figure laisse lire l'équilibre vers 12, après le
  calcul demandé en 2).
- « Lynx et lièvres » : coefficients inventés (dit dans l'énoncé) ; le retour à l'équilibre du second modèle est une conjecture, pas une preuve.
- « Les chaînes de Markov » : l'explication de la notion est répétée dans la version autonome, donc deux fois dans un PDF à deux versions.
