---
title: Écarts, lot verifs-mathoux-palotin (E114, E115) — journal
date: 2026-12-20
status: en cours
---

## Reprendre ici

_Mis à jour le 2026-12-20, ouverture._

- **État** : lot ouvert ; 14 vérifications à l'écran (E114 Mathoux : 7 lignes ; E115 Palotin : 7 lignes), aucune regardée · **Prochaine action** : serveur de dev du worktree (port 5176+), base locale, poser l'état de chaque ligne et regarder (`pnpm voir`, Playwright pour les animations) · **En attente de David** : rien · **Pièges** : `.env.local` = base locale ; ce qui cloche devient un nouvel écart V ou L, pas un correctif dans ce lot sans phase 0 · **Worktree / branche** : `../ubumaths-wt-ecarts-verifs-mathoux-palotin`, `fix/ecarts-verifs-mathoux-palotin`

---

## Les lignes à regarder

Détail : `git show ed589a513e:docs/wip/verifications-manuelles.md`.

### E114 · Mathoux

1. #1747 : réveil d'un Mathou décoré, lunettes et chapeau qui reviennent en fondu ; transformation animée d'un matou qui grandit avec un chapeau.
2. #1681 : race Matouriciel, motif gardé, panse vide.
3. #1582 : croissance (bond, confettis) et étoile (bond) sur la carte de fin de séance.
4. #1493, #1494 : Chatterie en clair et sombre (couronne, fraise, bâton, bonnet) ; point acquis puis raté deux fois (garde son stade, s'endort) ; notion acquise (★ et nom de la classe).
5. #1498 : Mathou endormi sans carte due, seul « Réveiller » (ouvre l'Entraînement).
6. #1685, #1689 : « +2 gidouilles pour ta révision du jour » en fin de paquet de révision.

### E115 · Palotin

1. #2595 : 5 réponses de Contrôle blanc le même jour, pas de fête.
2. #2544 : écusson de la pièce Cotice ; bulles de la maison (accueil, Chatterie) ; annonce de la sieste avec de vrais Mathoux endormis.
3. #1580 : bond sur une bonne réponse ; « déterminé » après une Constance perdue ; quiz de choix.
4. #1575 : annonce de fin de séance d'un lycéen ; bulle du Palotin après une évaluation.
5. #1471 : Pansées de la révision espacée (+20 une fois par jour) ; widget à jour sans recharger.
6. #1484 : tableau du prof, Constance à 0 (semaine passée non tenue).

## Constats
