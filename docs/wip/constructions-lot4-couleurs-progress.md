---
title: Colorier les pages du lot 4 de /constructions avec zone — journal
date: 2026-12-11
status: phase 0 validée, rien de codé
---

# Colorier les pages du lot 4 de `/constructions` (`zone`)

## Reprendre ici

_Mis à jour le 2026-12-11, à l'ouverture._

- **État** : chantier ouvert ; phase 0 validée (§ 2) ; rien de codé.
- **Prochaine action** : agent `geometry-expert` : ajouter les `zone(…)` aux 5 scripts de
  `src/lib/constructions-library/classiques-lot4.ts`, migration de retouche
  (`tsx scripts/constructions-bibliotheque/migration-contenu.ts retouches <fichier.sql>`), tests,
  vérification à l'écran sur `/constructions`, PR, merge **sans `db:migrate`**.
- **En attente de David** : après le merge, son `pnpm deploy:prod` (livre `zone`, #3868) ; ensuite
  seulement `db:migrate` (§ 3).
- **Pièges en cours** : `droite` est un mot réservé du DSL (nommer les arcs autrement) ; ordre de
  livraison (§ 3).
- **Worktree / branche** : `../ubumaths-wt-constructions-lot4-couleurs` · `feat/constructions-lot4-couleurs`.

## 1. Contexte

L'outil `zone(coin, [arc], coin, [arc], …)` est livré par #3868 (mergée le 2026-12-11, journal
`docs/archive/wip/outil-remplir-arcs-progress.md`, doc `docs/systeme/geometrie/dsl-builtins.md`).
Les pages du lot 4 (`docs/archive/wip/constructions-bibliotheque-progress.md` § 14-15) sont
**publiées en prod** en traits seuls : rosace à six pétales (I1), trilobe (I3), triangle de
Reuleaux (I2), ogive (I4), entrelacs (I7).

## 2. Phase 0 (validée par David, « je suis tes recos », 2026-12-11)

- **Quoi colorier** : les 6 pétales de la rosace ; les 3 lobes du trilobe ; le Reuleaux entier ;
  l'ogive au-dessus de [AB] ; les pétales de l'entrelacs (pas les trous entre les rosaces).
- **Couleur** : une seule teinte douce, le bleu par défaut à 30 % (aucun `remplissage=`).
- **Moment** : les zones apparaissent d'un coup **à la fin** de la construction, dans une étape
  « on colorie » (`@instruction` dédiée), pour ne pas cacher les gestes au compas.
- **Comportements** : nominal, les 5 pages se jouent jusqu'au bout et finissent coloriées ; limite,
  une page retouchée par le prof dans l'éditeur n'est pas écrasée (garde de la migration de
  retouche) ; erreur, un script qui ne se joue plus fait rougir le test, pas la prod.
- **Accès** : aucun changement (contenu seul). Revue : aucune (contenu), rendu vu à l'écran.

## 3. Livraison : l'ordre compte

Les 5 pages sont publiées : une migration jouée avant que `zone` soit en prod casse leur script en
prod (mémoire « retouche d'un modèle publié avec un outil neuf »). Donc :

1. PR de contenu (scripts + migration de retouche), mergée, **pas de `db:migrate`** ;
2. `pnpm deploy:prod` **par David** (livre #3868 et ces scripts) ;
3. vérifier que `origin/production` contient `zone` (`git grep handleZone origin/production`), puis
   `migration list --linked` (notre migration seule en attente), puis `db:migrate`, puis md5 des
   5 scripts en prod égal à la source (lecture seule).
