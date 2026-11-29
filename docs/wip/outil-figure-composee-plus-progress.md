# Chantier `outil-figure-composee-plus` — outils n° 99, puis 98

## Reprendre ici

_Mis à jour le 2026-11-29, après #3430._

- **État** : outil 99 livré (#3430, au § 4 « Livré » d'`outils-manquants.md`) · **Prochaine action** : phase 0
  de l'outil 98 (le triangle puis son cercle circonscrit, 6-207) dans un worktree neuf ·
  **En attente de David** : rien · **Pièges en cours** : même module que `triangle-losange`,
  `construire-mesurer`, `codes-symetrique` : `merge origin/main` avant la PR ; le typecheck est souvent pris
  par une autre session (exit 2 = attendre) · **Worktree / branche** : à recréer
  (`../ubumaths-wt-outil-figure-composee-plus`, `feat/outil-figure-composee-plus`)

Lot pris le 2026-11-29 (`docs/wip/outils-lots.md`). Outils, dans l'ordre : **99** (plusieurs droites et leur point
d'intersection), puis **98** (le triangle puis son cercle circonscrit). Une PR par outil.

## 1. Outil 99 — plusieurs droites et leur point d'intersection (phase 0)

Ce qui existe : plusieurs `verifier: droite … = mediatrice(…)` dans une figure, oui ; mais une droite ne se mêle à
rien d'autre (« une droite à construire ne se mêle pas à d'autres vérifications »), donc pas de point
d'intersection à marquer après. Le programme de construction (figure composée, une étape par `verifier:`) ne prend
pas encore les droites à construire.

**Syntaxe proposée** (la droite devient une étape d'un programme de construction) :

```
outils: droite, compas, point
verifier: droite m = mediatrice(A, B)
verifier: droite m' = mediatrice(B, C)
verifier: point O = intersection(m, m')
```

`m` et `m'` nomment les droites des étapes d'avant ; le point les reprend par leur nom.

**Nominal** (6-177, triangle ABC tracé) : l'élève trace au compas les arcs, puis la médiatrice de [AB], celle de
[BC], et marque leur croisement O → juste. Avec une troisième étape `droite m'' = mediatrice(A, C)` avant le point,
il voit que la troisième passe aussi par O.

**Erreurs** (le verdict est celui de la première étape fausse, comme aujourd'hui) :

- la médiatrice de [BC] tracée à l'œil → « Étape 2 : Ta droite est tracée à l'œil : construis-la avec tes
  instruments. » ;
- les deux médiatrices justes, O marqué au croisement d'une médiatrice et d'un arc → « Étape 3 : … » (le message
  actuel du point mal placé) ;
- O posé à l'œil, sur aucun croisement → le message actuel du point placé à l'œil.

**Limites et refus à la publication** (erreurs d'auteur) :

- `intersection(m, m')` qui nomme une droite d'une étape d'après, ou inconnue → refus ;
- deux droites parallèles (pas de croisement), ou un croisement hors de la fenêtre → refus ;
- toutes les droites acceptées seules aujourd'hui (médiatrice, bissectrice, perpendiculaire, parallèle) deviennent
  des étapes possibles, et se mêlent aussi aux autres étapes (segment, cercle, point…).

**Questions** :

- **Q1** : la syntaxe `point O = intersection(m, m')` (par les noms des droites) te va ?
- **Q2** : papier uni seulement (médiatrices au compas, comme 6G3B), ou aussi sur quadrillage ? Je propose papier uni
  seulement pour ce PR.
- **Q3** : les trois médiatrices concourantes (6-177) : la troisième est une étape comme les autres (jugée), d'accord ?

Réponse de David (2026-11-29) : « je te suis » : Q1 oui, Q2 papier uni seulement, Q3 oui.

## Journal

- 2026-11-29 : lot repris (réservé par `pnpm outils lancer`), worktree mis à jour, phase 0 du 99 écrite.
- 2026-11-29 : outil 99 codé : `droite` famille de figure composée (`compositeFamilyOf`), `point O =
intersection(m, m')` résolu par `resolveNamedLines` dans `stepAt`, `judgeLines` avec `others`. 4 tests
  anciens qui assertaient « une droite ne se mêle à rien » réécrits (une mesure à la place). Rendu vu
  (capture du navigateur de test) : juste ; « Étape 2 : Trace la médiatrice de [AC]. » avec les deux
  médiatrices en pointillés et O à la correction.
- 2026-11-29 : revue (`code-reviewer`, Opus), corrigé avec un test chacun : milieu marqué à la règle pris
  pour un point de trop ou pour l'essai de O ; `intersection(mediatrice…, mediatrice…)` seul sautait les
  gardes des droites (accepté seulement pour des droites d'étapes d'avant) ; une règle donnée pour
  `segment AB = 4,5 cm` imposait la médiatrice à la règle ; message pour `intersection(m, c)` avec c un trait
  de la figure ; droites des autres étapes prises du côté de l'élève.
- 2026-11-29 : #3430 mergée (conflit sur la ligne « Vérifié » de deux docs, résolu) ; worktree retiré.
