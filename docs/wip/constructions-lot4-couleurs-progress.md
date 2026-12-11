---
title: Colorier les pages du lot 4 de /constructions avec zone — journal
date: 2026-12-11
status: mergé (#3876), db:migrate après deploy:prod
---

# Colorier les pages du lot 4 de `/constructions` (`zone`)

## Reprendre ici

_Mis à jour le 2026-12-11, après #3876 (mergée, sans `db:migrate`)._

- **État** : scripts coloriés et migration `20261211154811` sur `main` ; migration jouée en LOCAL
  seulement, PAS en prod. Worktree retiré.
- **Prochaine action** : `zone` est en prod (v0.147.0, 2026-12-11 16:51) ; garde revérifiée (md5 des
  5 scripts = « avant ») ; seule `20261211154811` en attente. `pnpm db:migrate` refusé à Claude par
  le classifieur → **David lance `! cd ~/Coding/js/ubumaths && pnpm db:migrate`**, puis Claude
  vérifie md5 en prod = source.
- **En attente de David** : ce `db:migrate` ; avis sur « zones d'un coup » (§ 4, écart 1).
- **Pièges en cours** : ne jamais `db:migrate` avant le deploy (pages publiées) ; commande
  `retouches-lot4`, pas `retouches`.
- **Worktree / branche** : aucun (travail suivant depuis le dépôt principal).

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

## 4. Réalisation (2026-12-11)

- Une étape « N. On colorie … » à la fin de chaque page, sans `remplissage=` : rosace 6 zones,
  ogive 1, trilobe 3 (chaque lobe = disque moins sa part dans le triangle, le triangle reste
  blanc), Reuleaux 1, entrelacs 24 (4 rosaces × 6 pétales, trous blancs).
- Script de migration : nouvelle commande `retouches-lot4` (suffixe `_retouches_lot4.sql`),
  en-tête de retouche paramétré (`RetouchContext`), `lot4AsArrived` pour que l'arrivée du lot 4 se
  régénère à l'identique.
- Tests : `classiques-lot4-zones.test.ts` (rouge avant, vert après : nombre et aire des zones, aucun
  arc après la 1re zone, une seule étape « On colorie », pas de `remplissage=`) ; 444 tests verts.
- Écran : les 5 pages jouées jusqu'au bout (Chromium, serveur du worktree, base locale à jour) :
  coloriées comme décidé, aucune erreur de console.
- **Écart 1 (à dire à David)** : le moteur fait un pas par `zone(…)` ; « d'un coup » est approché
  par `@vitesse(5)`, 100 ms par zone (0,6 s rosace, 2,4 s entrelacs). Un vrai « d'un coup »
  demanderait une zone par rosace passant plusieurs fois par le centre, ou une évolution du moteur.
- Revue (`code-reviewer`, Sonnet) : aucun bug ; migration commitée = celle que génère le script
  (octet pour octet). Garde vérifiée en prod (lecture seule, 2026-12-11) : md5 des 5 `dsl_script`
  = md5 des scripts « d'avant » de la migration, donc les 5 `update` toucheront leurs lignes.
  À refaire juste avant `db:migrate` (un prof peut avoir retouché une page entre-temps).
