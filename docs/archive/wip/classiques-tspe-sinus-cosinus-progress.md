---
title: Chantier classiques-tspe-sinus-cosinus — grands classiques de « Sinus et cosinus » (Tle spé)
date: 2026-12-25
status: clos le 2026-12-25
---

# Chantier classiques-tspe-sinus-cosinus — grands classiques de « Sinus et cosinus » (Tle spé)

## Reprendre ici

- **État** : clos. #4608 mergée, fiches écrites en prod en brouillon le 2026-12-25 : « Grands classiques » `e033ba30`
  (5 exercices), « Pour aller plus loin » `6ff66f28` (3 exercices). 8 PDF (énoncé et corrigé) régénérés depuis la base, 0 débord.
- **Prochaine action** : aucune.
- **En attente de David** : relire et publier les brouillons. Second arc de l'arc-en-ciel (6 b et c) supprimable si trop long.
- **Pièges** : `\varphi` et `\varepsilon` cassent le PDF ; défauts du générateur inscrits : V389, V390.
- **Worktree** : retiré.

## Décisions

- Contenu : [liste de Tle spé](../../wip/classiques-liste-tspe.md), en entier, sans ajout. Sources et plan :
  `data/fiches/classiques-tspe-sinus-cosinus/`.
- La fonction tangente est un approfondissement du programme (TSPE-460) : note, aucun point, comme les asymptotes obliques.
- Signal carré : étudié par la dérivée des sommes, sans intégrale (chapitre suivant).

## Relevé en base (prod, 2026-12-25)

- Aucun des huit titres n'existe ; rien à marquer. Voisin : « Une fonction continue de [0 ; 1] dans [0 ; 1] a un point fixe » donne
  l'existence de la solution de cos x = x ; ici, la convergence et sa vitesse.
- Notion unique des deux fiches : « Fonctions trigonométriques » (les fiches de même titre sont en 1re spé).

## Découpage

- [x] Conventions, plan, rangement
- [x] Rédaction « Grands classiques » (5 exercices, 5 variantes autonomes), pages relues
- [x] Rédaction « Pour aller plus loin » (3 exercices, 1 variante autonome), pages relues
- [x] Simulation, essai local
- [x] PR mergée (#4608)
- [x] `--publier` par David, contrôle en base et PDF
