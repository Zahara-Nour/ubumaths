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

## 2. Outil 98 — le triangle puis son cercle circonscrit (phase 0)

Ce qui existe : `triangle ABC : …` (l'élève construit C) ne se mêle qu'à ses mesures (outil 97) ;
`cercle c = cercle_circonscrit(A, B, C)` se mêle déjà aux étapes d'une figure composée, mais sur un triangle
**tracé**. Le programme de construction (outil 45) sait déjà reprendre un point construit par l'élève à une étape
d'avant (C et D du carré coté), à SA position.

**Syntaxe proposée** (deux lignes, le triangle devient une étape) :

```
outils: segment, droite, compas, report
verifier: triangle ABC : AC = u ; BC = v
verifier: cercle c = cercle_circonscrit(A, B, C)
---
A = point(2, 3)
B = point(7, 3)
segment(A, B)
u = segment(…)   v = segment(…)
```

Le C du cercle est **le C de l'élève**, d'un côté de (AB) ou de l'autre.

**Nominal** (6G6F, 6-207) : l'élève construit C au compas (les deux reports), trace [AC] et [BC], puis deux
médiatrices et le cercle de centre leur croisement passant par A → juste. 6G6F-1 : même chose avec un triangle
rectangle (`CAB = 90 ; AC = 4 cm`) ou isocèle (`AC = u ; BC = u`).

**Erreurs** (verdict de la première étape fausse, messages actuels) :

- C mal construit → « Étape 1 : … » (le message du triangle), le cercle n'est pas jugé ;
- triangle juste, cercle à l'œil → « Étape 2 : Ton cercle est tracé à l'œil… » ;
- triangle juste, cercle sur une seule médiatrice → « Étape 2 : Ton cercle passe par A et B mais pas par C ».
- Les arcs du triangle ne sont pas « de trop » pour le cercle, ni les médiatrices pour le triangle.

**Limites et refus à la publication** (erreurs d'auteur) :

- papier uni seulement ;
- le cercle entier et deux médiatrices constructibles dans la fenêtre **pour les deux C possibles** (de part et
  d'autre de (AB)), sinon refus ;
- un triangle dont C n'est pas fixé (`CAB = 90` seul : C n'importe où sur la perpendiculaire) → refus ;
- le cercle nomme les trois sommets du triangle d'avant (pas un cercle d'un autre triangle).

**Questions** :

- **Q1** : la syntaxe en deux lignes `verifier:` (triangle, puis cercle) te va ?
- **Q2** : tous les triangles de papier uni deviennent des étapes (trois longueurs, côté et deux angles, deux
  côtés et l'angle, rectangle à l'équerre), ou seulement les trois longueurs et le rectangle (ceux de 6G6F,
  6G6F-1) ? Je propose **tous** : le code est le même.
- **Q3** : le triangle se mêle aux autres étapes aussi (point O = centre(…), droites, segments…), pas seulement au
  cercle ? Je propose **oui**, et **pas** avec ses mesures (outil 97) dans la même figure, pour ce PR.

Réponse de David (2026-11-29) : « je te suis » : Q1 oui, Q2 tous les triangles de papier uni, Q3 oui, sans les
mesures.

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
- 2026-11-29 : worktree recréé, phase 0 du 98 écrite (§ 2), en attente de David.
- 2026-11-29 : réponse de David « je te suis ». Outil 98 codé : `triangle` famille de figure composée
  (sauf le triangle à reproduire), C repris par `triangleSolution` du côté de l'élève, garde de l'auteur
  pour chaque C possible (`assertStepsFrom`). 3 tests anciens qui assertaient « le triangle ne se mêle à
  rien » réécrits. Rendu vu (capture du navigateur de test) : juste ; « Étape 2 : Trace le cercle
  circonscrit au triangle ABC. » avec le cercle du C de l'élève et deux médiatrices à la correction.
- 2026-11-30 : revue (`code-reviewer`, Opus), corrigé avec un test chacun : C repris par l'heuristique
  des bouts de segments (un essai abandonné vers l'autre C faisait juger faux le bon cercle) → C dont
  [AC] et [BC] sont tracés, deux triangles → « Trace un seul triangle ABC. » ; `segment AB = 6 cm` puis
  triangle accepté mais élève juste jugé faux → refusé au parseur (A ou B construit avant) ; refus
  « C pas fixé » seulement si une étape suit ; rendu du triangle à la correction asserté.
