---
title: Chantier classiques-tspe-sinus-cosinus — grands classiques de « Sinus et cosinus » (Tle spé)
date: 2026-12-25
status: en cours
---

# Chantier classiques-tspe-sinus-cosinus — grands classiques de « Sinus et cosinus » (Tle spé)

## Reprendre ici

- **État** : conventions, plan et rangement écrits ; rédaction en cours.
- **Prochaine action** : rédaction des deux fiches, relecture des pages, simulation, essai local, PR.
- **En attente de David** : rien.
- **Pièges** : ni formules d'addition, ni fonction tangente dans « Grands classiques » ; `\varphi` et `\varepsilon` cassent le PDF.
- **Worktree** : `../ubumaths-wt-classiques-tspe-sinus-cosinus`, branche `feat/classiques-tspe-sinus-cosinus`.

## Décisions

- Contenu : [liste de Tle spé](classiques-liste-tspe.md), en entier, sans ajout. Sources et plan :
  `data/fiches/classiques-tspe-sinus-cosinus/`.
- La fonction tangente est un approfondissement du programme (TSPE-460) : note, aucun point, comme les asymptotes obliques.
- Signal carré : étudié par la dérivée des sommes, sans intégrale (chapitre suivant).

## Relevé en base (prod, 2026-12-25)

- Aucun des huit titres n'existe ; rien à marquer. Voisin : « Une fonction continue de [0 ; 1] dans [0 ; 1] a un point fixe » donne
  l'existence de la solution de cos x = x ; ici, la convergence et sa vitesse.
- Notion unique des deux fiches : « Fonctions trigonométriques » (les fiches de même titre sont en 1re spé).

## Découpage

- [x] Conventions, plan, rangement
- [ ] Rédaction « Grands classiques » (5 exercices, 5 variantes autonomes), pages relues
- [ ] Rédaction « Pour aller plus loin » (3 exercices, 1 variante autonome), pages relues
- [ ] Simulation, essai local
- [ ] PR mergée
- [ ] `--publier` par David, contrôle en base et PDF
