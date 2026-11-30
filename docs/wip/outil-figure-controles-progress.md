---
title: Lot d'outils `figure-controles` (outils n° 1, puis 71)
date: 2026-11-30
status: outil 1 livré (#3472, #3479, #3488) ; 71a livré (#3491) ; 71b livré (#3494) ; 71c en PR
---

# Lot `figure-controles` — outils n° 1, puis 71

## Reprendre ici

_Mis à jour le 2026-12-01, 71c en PR._

- **État** : outil n° 1 fini (#3472, #3479, #3488). Outil 71 : 71a (#3491), 71b (#3494), 71c en PR
  (branche `feat/outil-figure-controles-71c`). Lot `figure-controles` fini avec 71c ; listes d'outils à jour
  dans la PR (n° 1 et 71 versés au § 4 de `outils-manquants.md`).
- **Prochaine action** : merger 71c, puis versement du chantier (le durable est déjà dans `docs/systeme/`) :
  journal à archiver (`docs/archive/wip/`).
- **En attente de David** : rien.
- **Pièges en cours** : `merge origin/main` avant chaque PR ; la ligne « Vérifié le… » de
  `docs/systeme/ubumark.md` et `questions.md` est en conflit à chaque fusion (prendre celle de `main`,
  remettre ses mentions). Commit : corps ≤ 100 caractères par ligne.
- **Worktree / branche** : `ubumaths-wt-outil-figure-controles-71c` / `feat/outil-figure-controles-71c`.

---

## 0. Ce que dit la liste (outils-manquants.md § 1)

- **n° 1** — reste : image par translation tracée (3e) ; angle non adjacent au côté (`controles-figure` § 21) ;
  image d'une droite, d'une demi-droite, d'un cercle par `symetrique par d` (aujourd'hui seuls les segments et
  les côtés de polygones sont transformés, `symmetry.ts`). 6-207, 3-024 à 026.
- **n° 71** — rotation et homothétie sur papier uni (après le n° 1, phase 0 à part).
- Décisions passées : 2026-11-06, translation « pas maintenant », angle non adjacent « pas d'outil » (le modèle
  pose le calcul du 3e angle dans une case). 2026-11-30 : David veut faire **tous** les outils restants.

Code lu : `src/lib/questions/construction/symmetry.ts` (juge par morceaux fusionnés, messages « glissé »,
« axe oblique », « il manque », « dépasse »), `point.ts`, `types/construction.ts` (palette `symetrique` :
segment, droite, équerre, compas ; tracés élève : segment, droite, demi-droite, cercle).

## 1. Phase 0 — outil n° 1 (proposée le 2026-11-30)

Découpage proposé : **trois PR**, 1a puis 1b puis 1c.

### 1a. Symétrique d'une droite, d'une demi-droite, d'un cercle (6-207, 6e « symétrie axiale »)

Rien de neuf à écrire pour l'auteur : `symetrique par d` transforme désormais **aussi** les droites, demi-droites
et cercles de la figure (sauf l'axe). Exemple : figure avec la droite (AB), la demi-droite [CE) et le cercle de
centre O passant par M, axe (d) ; l'élève trace (A'B'), [C'E') et le cercle de centre O'.

- **Nominal** : la droite image tracée à l'outil Droite (n'importe quels deux points dessus) ; la demi-droite à
  l'outil Demi-droite, partant de l'image de l'origine et du bon côté ; le cercle au compas, centre sur l'image du
  centre, même rayon. Juste.
- **Limites** : une droite image tracée en plusieurs morceaux de segments → refusée (une droite ne s'arrête pas) ;
  un segment repassé sur la droite de départ → sans effet, comme aujourd'hui.
- **Erreurs** (messages) :
  - segment posé là où il faut une droite : « Une droite ne s'arrête pas : trace-la avec l'outil Droite. » ;
  - demi-droite qui part du bon point dans le mauvais sens : « Ta demi-droite part du bon point mais pas du bon
    côté. » ;
  - cercle au bon centre, mauvais rayon : « Le symétrique d'un cercle a le même rayon. » ;
  - cercle de même rayon, centre ailleurs : « Ce cercle n'est pas à sa place : son centre doit être le symétrique
    de O. » ;
  - droite glissée au lieu d'être retournée : message « ta figure a glissé » d'aujourd'hui.
- Papier uni : centre du cercle construit (équerre + compas, comme un point symétrique), rayon pris au compas sur
  le cercle de départ. Quadrillage : la palette gagne Demi-droite et Compas seulement si la figure en a besoin.

### 1b. Image par une translation, tracée (3-024)

Syntaxe proposée, calquée sur le symétrique :

```
verifier: translation de A vers B
verifier: translation E ; F ; G de A vers B
```

« l'image de tout ce qui est tracé (sauf le vecteur) par la translation qui transforme A en B ». **Quadrillage
seulement** (le parallélogramme au compas sur papier uni = plus tard, avec le n° 71). Exemple : triangle EFG,
flèche de A vers B (3 carreaux à droite, 1 en haut) ; l'élève trace E'F'G'.

- **Nominal** : E'F'G' au segment, à la bonne place. Juste.
- **Limite** : traits repassés sur la figure ou sur la flèche → sans effet ; image en morceaux → juste.
- **Erreurs** :
  - glissé dans l'autre sens : « Tu as fait glisser dans le mauvais sens : la translation va de A vers B. » ;
  - glissé d'un autre vecteur : « Ta figure a bien glissé, mais pas de A vers B : compte les carreaux. » ;
  - retournée (symétrique) : « Une translation fait glisser la figure sans la retourner. » ;
  - incomplète / qui dépasse : messages d'aujourd'hui.

### 1c. Triangle avec un angle non adjacent au côté (5e, somme des angles)

`verifier: triangle AB = 6 ; CAB = 40 ; ACB = 75` : l'élève doit d'abord calculer l'angle en B (65°), puis
construire comme aujourd'hui (rapporteur en A et en B).

- **Nominal** : 40° en A, 65° en B → juste.
- **Erreur typique** : 75° posé en B → « 75°, c'est l'angle en C : calcule d'abord l'angle en B. »
- Le 2026-11-06 tu avais dit « pas d'outil » (le calcul dans une case, puis la construction par les angles
  adjacents). D'où Q4.

### Questions

- **Q1** — 1a : les messages ci-dessus te vont ? (recommandé : oui)
- **Q2** — 1b : syntaxe `translation de A vers B` (recommandé), ou `translation par AB` ?
- **Q3** — 1b : quadrillage seulement, papier uni avec le n° 71 (recommandé) ?
- **Q4** — 1c : on le fait quand même (recommandé : oui, petit, et le message « 75°, c'est l'angle en C » vaut la
  peine), ou on garde « pas d'outil » ?
- **Q5** — Ordre 1a → 1b → 1c, une PR chacun (recommandé) ?

### Décisions de David (2026-11-30, « je te suis »)

Q1 messages de 1a gardés · Q2 `translation de A vers B` · Q3 translation sur quadrillage seulement (papier
uni avec le n° 71) · Q4 1c fait (message « 75°, c'est l'angle en C ») · Q5 ordre 1a → 1b → 1c, une PR chacun.

## 2. 1a — fait (2026-11-30)

- `symmetry.ts` : sans liste de points, droites, demi-droites et cercles VISIBLES (sauf l'axe) transformés ;
  `FigureShapes.circles` (lu par `figureShapes`). Droites et cercles de l'élève qui ne sont pas une image =
  construction (papier uni) ; ils donnent le message quand l'image manque. Demi-droite de l'élève qui n'est
  pas une image : fausse. Messages : « Une droite ne s'arrête pas… », « …pas du bon côté. », « …a le même
  rayon. », « …son centre doit être le symétrique de O. », « Ta figure a glissé » (droite parallèle).
- **Écart avec la phase 0** : la palette ne gagne pas seule Droite / Demi-droite / Compas ; l'auteur les écrit
  dans `outils:` et le bloc le demande sinon (erreur d'auteur qui donne la ligne). Le parseur ne construit pas
  la figure, il ne sait pas qu'elle a un cercle.
- `judge.ts` : la demi-droite admise dans un symétrique. `FigureACompleterView.svelte` : sur quadrillage, la
  Règle et le Compas vont aux nœuds dans un symétrique (sinon l'image exacte ne se trace pas : trouvé par le
  test d'écran). Correction : droites et demi-droites (`symmetrySolution`), cercles (`solutionCircles`).
- Mesure : les 7 modèles du dépôt qui utilisent `symetrique` (`scripts/questions/**`) n'ont que l'axe comme
  droite, aucun cercle : rien ne change pour eux. La prod n'a pas pu être lue (accès refusé à la session) :
  un modèle écrit à la main dans l'Atelier avec une droite ou un cercle en plus de l'axe exigerait désormais
  leur image, ou recevrait l'erreur d'auteur « outils: ».
- Tests : `construction-symetrique-droite-cercle.test.ts` (21, rouges avant le code), écran
  `figure-a-completer-symetrique-droite-cercle.svelte.test.ts` (2 : geste complet, message et correction).
  Aide à l'écriture : un exemple (vu à l'écran, `/aide-ecriture/blocs/figure-a-completer`, 0 erreur de console).
- Revue Opus : 1 bloquant (image invariante — droite perpendiculaire à l'axe, cercle centré sur l'axe,
  droite par le centre — exigée une seconde fois : réponse juste jugée fausse), 1 important (image intraçable
  aux nœuds acceptée : cercle de rayon 1,5, droite par un seul nœud), 2 mineurs (segment de trop sur la
  droite image toléré ; message qui nommait un centre caché). Tous corrigés, 8 tests rouges avant.

## 3. 1b — fait (2026-11-30)

- Nouvelle vérification `translation de A vers B` / `translation E ; F ; G de A vers B` (`TranslationCheck`,
  `readTranslation`, `translationError` : seule dans la figure, quadrillage, segment seul). Juge : celui du
  symétrique (`translationSettingOf` dans `symmetry.ts`) ; la flèche (vecteur, ou segment [AB] de l'auteur)
  n'est pas transformée et se repasse sans effet. Tout autre trait que le segment : réponse forgée.
- Messages : `slideOf` (vecteur du glissement) → « mauvais sens » si c'est −AB, sinon « compte les
  carreaux » ; `isFlipped` → « sans la retourner » ; sinon « …ce n'est pas l'image par la translation. »
- **Écart avec la phase 0** (trouvé par les tests) : « retournée » couvre aussi retournée **puis glissée**
  (axe vertical, horizontal ou diagonal du quadrillage), et le demi-tour : c'est le geste réel de l'élève
  (il retourne, puis pose ailleurs). Une droite, demi-droite ou un cercle visible sans liste de points =
  erreur d'auteur (la translation ne transforme que segments et polygones ; lister les points sinon).
- Tests : `construction-translation.test.ts` (24, rouges avant le code), écran
  `figure-a-completer-translation.svelte.test.ts` (2). Vu à l'écran (capture du navigateur du test) :
  flèche, tracé faux en orange, correction en pointillés verts, message. Aide à l'écriture : un exemple
  et une erreur (« Translation sans quadrillage »).
- Revue Opus : 1 bloquant (un côté de polygone confondu avec la flèche : « triangle ABC par la translation
  de A vers B », image juste jugée fausse et image sans [BB'] jugée juste) → la flèche n'est retirée que si
  c'est un segment seul de l'auteur ; 1 important (« Il manque une partie du symétrique. » pour une
  translation) → « Il manque une partie de l'image. » (`TRANSLATION_MISSING_FEEDBACK`). 3 tests rouges
  avant. Laissés : image de la flèche tracée en plus → « pas à sa place » (la flèche n'est pas à
  transformer, phase 0) ; quart de tour → message générique (hors phase 0).
- **Décisions de David (2026-11-30, « je te suis »)** : (1) image de la flèche tracée en plus → message
  à part, réponse fausse : « La flèche montre le glissement : elle ne se déplace pas. » (trait qui est
  l'image de [AB] par la translation, ou qui part de B dans le sens de la flèche avec sa longueur ; à
  faire en tête de la PR de 1c, test rouge d'abord) ; (2) « Il manque une partie de l'image. » gardé.

## 4. 1c et flèche de la translation — fait (2026-11-30)

- **Flèche déplacée** (décision 1 du § 3) : `Setting.arrow` = image de [AB] par la translation ; les
  traits mal placés tous dessus → « La flèche montre le glissement : elle ne se déplace pas. »
  (`TRANSLATION_ARROW_MOVED_FEEDBACK`) ; avec d'autres traits faux, ignorés et message des autres.
- **1c** : `triangle ABC : CAB = 40 ; ACB = 75` (`BCA` admis) ; le parseur remplace l'angle en C par
  l'angle adjacent calculé (`thirdAngle` sur `TriangleAngle`) : tout le reste (juge, palette,
  correction) est celui du triangle par un côté et deux angles. Angle en C avec une longueur :
  refusé. `thirdAngleFeedback` dans `angleFeedbackOf` ; `labelOf` redit `ACB = 75`.
- **Écart avec la phase 0** : la syntaxe n'a pas `AB = 6` (le côté [AB] est tracé dans la figure,
  comme pour tous les triangles) : `triangle ABC : CAB = 40 ; ACB = 75`.
- Tests : `construction-triangle-angle-non-adjacent.test.ts` (11, rouges avant), flèche dans
  `construction-translation.test.ts` (3 rouges avant), écran
  `figure-a-completer-triangle-angle-non-adjacent.svelte.test.ts` (capture vue : message, 40° et 65°
  codés). Aide à l'écriture : un exemple. Chrome (Claude dans Chrome) ne répondait pas.
- Revue Opus : aucun bloquant ; 1 important (angle calculé droit, `CAB = 40 ; ACB = 50` : message
  d'auteur « l'angle droit en B … pas avec un autre angle » alors que l'auteur n'a pas écrit d'angle en
  B) → message propre ; mineurs corrigés : message de la flèche seulement si la flèche est tracée
  (`FigureShapes.vectors`), test « calcule d'abord l'angle en A ». 2 tests rouges avant. Laissés : la
  flèche déplacée cache une image incomplète (corrigée au tour suivant) ; flèche déplacée trop longue
  → message générique ; 105° (180 − 75) en B → « mesure 105° au lieu de 65° » ; `labelOf` écrit
  toujours `ACB` (pas `BCA`).

## 5. Phase 0 — outil n° 71 (proposée le 2026-11-30)

Code lu : `construction/point.ts` (sur papier uni, `verifier: point` n'accepte que symétrique, milieu, centre
du cercle circonscrit, 4e sommet, croisement : erreur d'auteur sinon), `instruments.ts` (ce qui est
« construit » : un côté d'angle tiré du centre d'un repère du rapporteur ; un cercle centré sur un point
construit et passant par un point construit ; un point sur une graduation d'une règle bien posée, outil 38,
réservé au milieu). Sur quadrillage, `point A' = rotation(…)` / `homothetie(…)` sont déjà jugés (modèles
`idees-3e-transformations-neufs`). Les pièces existent : il faut ouvrir la porte, et des messages.

Découpage proposé : **trois PR**, 71a → 71b → 71c. Le réseau triangulaire (rotation de 60° / 120°) attend
l'outil 111 (papier pointé triangulaire) : hors de ce lot.

### 71a. Rotation sur papier uni (rapporteur et compas)

`verifier: point A' = rotation(A, centre=O, angle=50)` sans `grille:`. Angle entier (le rapporteur lit des
degrés), positif = sens inverse des aiguilles d'une montre, comme sur quadrillage. La palette gagne le
rapporteur. Geste de l'élève : repère à 50° depuis [OA), demi-droite de O par le repère, cercle de centre O
passant par A ; A' à l'intersection.

- **Nominal** : A' à l'intersection du côté de l'angle et du cercle. Juste.
- **Limite** : angle de 180° (A' = symétrique de A par O) accepté, construit au compas seul ; A' posé pile
  au bon endroit sans construction → « placé à l'œil » (comme aujourd'hui).
- **Erreurs** :
  - tourné dans l'autre sens : « Tu as tourné dans le mauvais sens : la rotation tourne dans le sens
    inverse des aiguilles d'une montre. » (ou « … dans le sens des aiguilles d'une montre. ») ;
  - bonne distance, mauvais angle : « L'angle AOA' doit mesurer 50°. » ;
  - bon angle, mauvaise distance : « OA' doit être égal à OA : garde l'écartement du compas. ».
- Erreurs d'auteur : angle non entier ; A' hors de la fenêtre (comme aujourd'hui).

### 71b. Homothétie sur papier uni (règle graduée)

`verifier: point A' = homothetie(A, centre=O, rapport=1.5)` sans `grille:`. Geste : droite (OA), règle
graduée posée avec son 0 en O le long de (OA), point marqué sur la graduation de OA' = 1,5 × OA (de
l'autre côté de O si le rapport est négatif). La palette gagne la règle graduée.

- **Nominal** : point sur la bonne graduation. Juste.
- **Erreurs** :
  - pas sur la droite (OA) : « O, A et A' doivent être alignés. » ;
  - mauvais côté de O : « Le rapport est positif : A' est du même côté de O que A. » (ou « négatif :
    A' est de l'autre côté de O. ») ;
  - aligné, bon côté, mauvaise distance : « OA' doit mesurer 1,5 fois OA. ».
- Erreur d'auteur : OA ou OA' qui ne tombe pas sur un millimètre (l'élève ne peut pas le mesurer).

### 71c. Translation d'un point sur papier uni (compas : parallélogramme)

`verifier: point M' = translation(M, vecteur=(A, B))` sans `grille:` (reste de la décision Q3 du § 1). Jugé
comme le 4e sommet du parallélogramme ABM'M (reports au compas : AM depuis B, AB depuis M).

- **Nominal** : M' à l'intersection des deux reports. Juste.
- **Erreurs** :
  - glissé dans l'autre sens (M − AB) : « Tu as fait glisser dans le mauvais sens : la translation va de
    A vers B. » (message de 1b) ;
  - autre intersection des reports (ABM'M croisé) : « Avec ce point, ABM'M est croisé : prends l'autre
    intersection. » (message du 4e sommet).

### Questions

- **Q1** — Découpage 71a → 71b → 71c, une PR chacun (recommandé) ?
- **Q2** — Points seulement (l'élève place A', B', C' ; les côtés du triangle image ne sont pas jugés,
  comme sur quadrillage aujourd'hui) (recommandé), ou aussi l'image tracée d'un triangle ?
- **Q3** — 71b : homothétie à la règle graduée (mesurer OA, multiplier, reporter) (recommandé), ou aussi
  par Thalès (parallèles) ? Thalès = plus tard.
- **Q4** — Les messages ci-dessus te vont ?

### Décisions de David (2026-11-30, « je te suis »)

Q1 71a → 71b → 71c, une PR chacun · Q2 points seulement · Q3 homothétie à la règle graduée seulement
(Thalès plus tard) · Q4 messages gardés.

## 6. 71a — rotation sur papier uni (2026-11-30)

- `rotationOf` (`types/construction.ts`, arguments nommés dans un ordre ou l'autre) ; palette déduite
  `plainPaperPointTools` (+ rapporteur) ; `outils:` admet le rapporteur pour une rotation sur papier uni ;
  le juge aussi (`judge.ts`, sinon un repère = réponse forgée).
- `point.ts` : `rotationSupportError` (angle entier, de -180 à 180 sauf 0 ; O et A visibles) ;
  `rotationFeedback` : mauvais sens (même distance, sur le côté de l'angle opposé), mauvais angle (même
  distance), mauvaise distance (sur le bon côté), sinon « pas à sa place ». Rien de neuf pour « construit » :
  le côté tiré du repère et le cercle de centre O par A existaient déjà.
- Correction (papier uni seulement, `pointSolution(…, { grid })`) : [OA], [OA'] en pointillés, codés
  égaux, arc de l'angle (`angleArc` de la vue, `bon-point-angle`). Sur quadrillage, le point seul, comme avant.
- **Écart avec la phase 0** : aucun. Remarque : sans trait [OA] dans la figure, la base du rapporteur doit
  viser A (posée ailleurs, elle ne s'appuie sur rien → « placé à l'œil »), comme pour un angle.
- Tests : `construction-point-rotation.test.ts` (20 ; 15 rouges avant le code, les verts : 180° et
  quadrillage, inchangés), écran `figure-a-completer-point-rotation-uni.svelte.test.ts` (2 : mauvais sens
  avec la correction, geste juste). Capture vue : [OA], [OA'] codés, arc 50°, message du sens.
  Aide à l'écriture : un exemple, valeurs et description de `verifier:` et `outils:`.
- Revue Opus : 3 importants, 1 mineur, tous corrigés (6 tests rouges avant, sauf le 180° déjà vert) :
  (1) rotation + symétrique ou milieu dans la même figure refusée par le parseur (rapporteur jugé par
  vérification, palette par figure) → `protractorAllowed` sur toute la figure ; (2) rotation en étape d'une
  figure composée acceptée mais impossible à réussir (repères retirés par `objectsFor`) → refusée
  (`compositeCoherenceError`) ; (3) rapporteur hors de la fenêtre ou fenêtre trop allongée non vérifiés →
  `protractorWindowError` + `protractorFits` (sauf 180°) ; (4, mineur) repère accepté par le juge sans
  rapporteur dans `outils:` → exigé.

## 7. 71b — homothétie sur papier uni (2026-11-30)

- `homothetyOf` (`types/construction.ts`, arguments nommés dans un ordre ou l'autre) ; `plainPaperPointTools`
  ajoute la règle graduée ; `outils:` l'admet pour une homothétie sur papier uni (`rulerHomothety` du
  parseur) ; le juge aussi (`judge.ts`, sinon une règle posée = réponse forgée).
- « Construit » : rien de neuf, l'option `rulerLength` de `constructionOf` (outil 38) — un point sur une
  graduation d'une règle bien posée (0 sur un point construit, vers un point construit ou le long d'un trait
  droit construit). Rapport négatif : la règle se pose le long de (OA) tracée, de l'autre côté de O.
- `point.ts` : `homothetySupportError` (rapport numérique ni 0 ni 1 ; O et A visibles ; OA et OA' sur un
  millimètre et sur la règle) ; `homothetyFeedback` : pas aligné, mauvais côté, sinon mauvaise distance.
  Refusée en figure composée (`compositeCoherenceError`), comme la rotation.
- Correction (papier uni) : [OA], [OA'] en pointillés, sans codage (choix : les longueurs diffèrent).
- Tests : `construction-point-homothetie.test.ts` (24 ; 18 rouges avant le code, les verts : symétrique
  sans règle, quadrillage inchangé, regle refusée sur quadrillage), écran
  `figure-a-completer-point-homothetie-uni.svelte.test.ts` (3 : palette, juste à 1,5, côté à -0,5 avec la
  correction). Capture vue : A' de l'autre côté de O, [OA] et [OA'] en pointillés, message du côté.
  Aide à l'écriture : un exemple, valeurs et description de `verifier:` et `outils:`.
- **Écart avec la phase 0** : aucun.
- Revue Opus : 1 important, 1 mineur, corrigés (3 tests rouges avant) : (1) `outils:` écrit sans `regle`
  (homothétie) ou sans `rapporteur` (rotation, déjà en 71a) = question impossible sans erreur d'auteur →
  refusé par le parseur (`coherenceError`) ; le test « juge seul » garde la défense du juge ; (2) milieu
  juste + A' à l'œil recevait le message du milieu → seulement si le point à l'œil est plus près d'un milieu.

## 8. 71c — translation d'un point sur papier uni (2026-12-01)

- `translationOf` (`types/construction.ts`) : `translation(M, vecteur=(A, B))` seulement (un vecteur nommé,
  `vecteur=v`, n'est pas pris : message des expressions permises). Rien de neuf pour « construit » ni pour la
  palette : le report y est depuis le lot 4 (4e sommet).
- `point.ts` : `translationSupportError` (A, B, M visibles ; M hors de (AB), sinon parallélogramme aplati,
  les arcs se touchent à peine) ; `translationFeedback` : point en M + BA → « mauvais sens » (message de 1b),
  sinon `parallelogramFeedback` sur MABM' nommé ABM'M (autre intersection des reports → « croisé »), sinon
  « pas à sa place ». Parseur : `outils:` sans `report` refusé ; refusée en figure composée (comme 71a, 71b).
- Correction (papier uni) : [AM], [BM'], [MM'] en pointillés, côtés opposés codés (même rendu que le 4e sommet).
- **Écarts avec la phase 0** (ajouts d'auteur, pas de choix d'élève) : M sur (AB) refusé ; `outils:` sans
  report refusé ; refus en figure composée.
- Tests : `construction-point-translation.test.ts` (19 ; 10 rouges avant le code, les verts : palette, geste
  juste, à l'œil, sur B, quadrillage inchangé, parallèles à l'équerre), écran
  `figure-a-completer-point-translation-uni.svelte.test.ts` (3 : palette, deux reports juste, croisé avec la
  correction). Capture vue : point croisé, message, ABM'M en pointillés codés.
  Aide à l'écriture : un exemple, valeurs et description de `verifier:` et `outils:`, message de la
  translation tracée sans quadrillage.
- Revue Opus : aucun faux jugement ; 1 important, 2 mineurs (3 tests rouges avant) : (1) angle ABM droit,
  M + BA est aussi l'autre intersection des reports → le message « croisé » passe d'abord ; (2) M presque
  sur (AB) passait la garde « aplati » (tolérance numérique) → seuil de 0,5 unité ; (3) `translation(B,
vecteur=(A, B))` : déjà refusée par le langage des figures (« ne se calcule pas »), test seulement.
