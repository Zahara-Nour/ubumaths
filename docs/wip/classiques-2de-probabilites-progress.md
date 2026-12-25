---
title: Chantier classiques-2de-probabilites — grands classiques des probabilités conditionnelles (2de)
date: 2026-12-25
status: en cours
---

# Chantier classiques-2de-probabilites — grands classiques de « Ne pas se laisser piéger par un test » (2de)

## Reprendre ici

_Mis à jour le 2026-12-25._

- **État** : les deux fiches rédigées et relues (FR, EN, corrigés) ; simulation sur la prod et essai local réussis ; PR #4642 mergée le 2026-12-25.
- **Prochaine action** : après le `--publier` de David : contrôle en base (7 exercices, 4 sections, brouillon), PDF, clôture du lot.
- **En attente de David** : `! pnpm classiques:creer data/fiches/classiques-2de-probabilites --publier` depuis le dépôt principal.
- **Pièges** : ni indépendance ni probabilités totales nommées dans « Grands classiques » (programme de 2de) ; un seul script commun, ne pas le
  modifier ; `fiche:verifier` depuis le worktree : `PYTHON_FICHES=<dépôt principal>/scripts/fiches/.venv/bin/python` ; ne jamais `git add -f` un
  dossier entier (PDF et PNG).
- **Worktree** : retiré ; la suite se fait dans le dépôt principal (doc seule).

## Décisions

- Contenu : [liste de 2de](classiques-liste-2de.md), en entier, sans ajout : cinq classiques, un « Vers la 1re », un « Au-delà ».

## Relevé en base (prod, 2026-12-25)

- Aucun des sept sujets n'existe. À marquer : « Test de dépistage » `8ecb100a`. Voisin : « Des courriels classés indésirables par la messagerie » `0b0b41f9` (bac).

## Découpage

- [x] Conventions, plan, rangement
- [x] Rédaction « Grands classiques » (5 exercices, 5 variantes autonomes), pages relues
- [x] Rédaction « Pour aller plus loin » (2 exercices, 2 variantes autonomes), pages relues
- [x] Simulation, essai local
- [x] PR mergée (#4642)
- [ ] `--publier` par David, contrôle en base et PDF

## À regarder à la relecture (David)

- « Pour aller plus loin » : énoncés longs (1 à 1,5 page), la notion est expliquée aussi en autonome. « Le filtre antispam » : dernière question
  lourde (301/6231), retirable avec ses assertions ; en autonome, un tableau se coupe entre deux colonnes dans le PDF à deux versions.
- « Monty Hall » guidé est le plus long (5 questions, 13 sous-questions).
- « Les deux enfants », question du mardi : le résultat dépend de la façon d'apprendre l'information, l'énoncé la précise.
- « L'erreur du procureur » : fraction à étages petite au PDF.
- Dates : d'Alembert 1754, rapport de 1904, Selvin 1975 et 1990 vérifiés sur sources ; Gardner 1959 (deux enfants) et le titre du livre de
  Bertrand (1889) non retrouvés dans la recherche faite.
