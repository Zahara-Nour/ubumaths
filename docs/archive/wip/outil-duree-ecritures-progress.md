---
title: Lot d'outils duree-ecritures (outil 109)
date: 2026-11-30
status: clos le 2026-11-30 (#3496)
---

# Lot `duree-ecritures`

## Reprendre ici

_Mis à jour le 2026-11-30, après #3496._

- **État** : lot clos, outil 109 livré (#3496), journal archivé · **Prochaine action** : aucune · **En attente de David** : rien · **Pièges en cours** : « M ∈ utes » affiché dans la case (raccourci MathLive, hors outil) · **Worktree / branche** : retirés

## Outil 109 : mots en majuscule et « et »

Ligne d'`outils-manquants.md` : la case à unité ne lit ni « 3 Ans », « 2 Jours 5 Heures », ni
« 3 ans et 5 mois », « 2 h et 15 min ». Décision de David (2026-11-30, recommandation de la revue de
#3470 suivie, journal archivé `outil-duree-composee`) : accepter les deux sans remarque ; mots entiers
seulement (« 2 J 5 h » reste refusé : J = joule) ; « et » seulement entre deux morceaux. Phase 0 donc
déjà tranchée : pas de nouvelle question.

Choix de détail, dans l'esprit de la décision : « mot entier » = deux lettres ou plus (« Min », « MIN »,
« Mn » → message sur l'abréviation) ; « Et » accepté comme « et » ; « 2 h et 15 » perfectible comme
« 2 h 15 ».

Réalisation : `composite-duration.ts` (`durationWriting`, « et » dans `TERM_PATTERN`, recollage des
raccourcis sans le « et »), tests `composite-duration-ecritures.test.ts`, doc `grandeurs.md`.

Vu au vrai clavier (`e2e/verifs/durees-ecritures.spec.ts`, « Ajouter des durées », graine 5, 4 h 8 min) :
« 4 Heures 8 Minutes », « 4 Heures 8 Min », « 4 h et 8 min », « 4 Heures et 8 Minutes » justes ;
« 4 H 8 min » faux ; « 4 h et 8 » forme à améliorer. « Minutes » arrive `M\in utes` (raccourci « in »),
affiché « M ∈ utes » dans la case : défaut d'affichage de MathLive, déjà là pour « sema∈es », hors outil.

Revue (Opus, 2026-11-30) : aucun bloquant. Pris : « MN » figé par un test (message sur l'abréviation) ;
doc : « et » en toute casse.
