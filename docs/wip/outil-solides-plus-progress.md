---
title: Lot d'outils solides-plus (outils 100 et 107)
date: 2026-11-29
status: outil 100 livré (#3433), outil 107 à faire
---

# Lot `solides-plus` — outils 100, puis 107

## Reprendre ici

_Mis à jour le 2026-11-29, après #3433._

- **État** : outil 100 livré (#3433) ; outil 107 (assemblage) codé et commité, tests verts, typecheck 0, lint rapide 0, rendu vu, branche poussée ; revue `code-reviewer` (Sonnet) lancée avant un /clear, résultat non noté ici.
- **Prochaine action** : relancer la revue `code-reviewer` (Sonnet) sur `git diff origin/main`, corriger, puis PR et merge ; ensuite passer le 107 au § 4 « Livré » d'`outils-manquants.md` et clore le lot.
- **En attente de David** : rien (phase 0 du 107 validée le 2026-11-29).
- **Pièges en cours** : la pose est rangée dans la forme (`prisme-hexagone-couche`, `prisme-triangle-debout`) ; un assemblage range son profil dans `dims`, d'où `solideTopology(form, dims)` ; ` ```patron ` refuse toute forme hors `PATRON_SOLIDS`.
- **Worktree / branche** : `../ubumaths-wt-outil-solides-plus` · `feat/outil-solides-plus`.

## Outil 100 — prisme et pyramide à base de 5 à 8 côtés, prisme couché

Sert CM2-098 et CM1-109 : « nommer un solide dessiné » (leur 6G8autoA) montre des prismes et des
pyramides à base de 3 à 8 côtés, et des prismes couchés. Notre bloc ` ```solide ` ne dessine
aujourd'hui que le prisme à base triangulaire (toujours couché : le triangle devant, posé sur une
face rectangulaire) et la pyramide à base carrée, rectangulaire ou triangulaire (toujours debout).

### Ce que le prof écrit (proposition)

```solide
forme: prisme hexagone 2 5
```

- Bases nouvelles, **polygones réguliers** : `pentagone`, `hexagone`, `heptagone`, `octogone`.
- Prisme : `prisme hexagone a L` (côté de la base, longueur de l'axe).
- Pyramide : `pyramide hexagone a h` (côté de la base, hauteur), toujours debout.
- Position du prisme : nouvelle clé `pose: debout` (base dessous, axe vertical) ou `pose: couche`
  (base devant, posée sur une face rectangulaire, axe vers le fond, comme le prisme triangulaire
  d'aujourd'hui).

### Comportements

- **Nominal** : `forme: prisme hexagone 2 5` + `pose: couche` → l'hexagone devant, posé sur un
  côté, l'axe qui part vers le fond, arêtes cachées en tirets, figure que l'élève peut tourner
  comme les autres. L'élève voit un « tube à six pans couché » et doit répondre « prisme » (le
  modèle de question n'est pas dans ce lot).
- **Nominal** : `forme: pyramide pentagone 3 4` → base à cinq côtés posée, sommet au-dessus du
  centre ; `cotes: cm` écrit le côté de la base et la hauteur (en tirets, renvoyée hors du
  solide, comme la pyramide carrée).
- **Sommets** : `sommets:` attend le bon nombre de noms (12 pour un prisme hexagonal, 6 pour une
  pyramide pentagonale) ; ordre : prisme = une base puis l'autre, dans le même sens ; pyramide =
  le sommet d'abord, puis la base (comme aujourd'hui).
- **`marquer:`, `points:`** : marchent comme sur les autres polyèdres (`face dessous`, `face
dessus` ou `face devant` selon la pose, `arete AB`, `I milieu AB`, `O centre ABCDEF`).
- **Limite** : `prisme triangle` et les trois pyramides d'aujourd'hui ne changent pas de dessin.
- **Erreur** : `forme: prisme dodecagone 2 5` → « base inconnue (bases possibles : triangle,
  triangle-rectangle, pentagone, hexagone, heptagone, octogone) » ; `forme: pyramide hexagone 2`
  → « une pyramide a 2 dimensions (forme: pyramide hexagone a h) » ; `pose:` sur une pyramide, un
  cube ou un solide rond → refusé (« pose : seulement pour un prisme »).
- `section:` reste réservé au cube, au pavé, au cylindre et à la boule.

### Questions à David

- **Q1** : bases régulières seulement (pentagone, hexagone… réguliers) ? Je le propose : c'est ce
  que montrent les manuels et leur 6G8autoA.
- **Q2** : la position par une clé à part `pose: debout | couche`, ou un mot au bout de la forme
  (`forme: prisme hexagone 2 5 couche`) ?
- **Q3** : sans `pose:`, le prisme à 5-8 côtés est **debout** (le dessin des manuels) ; le
  prisme triangulaire reste couché sans `pose:` (rien ne change en prod) et prend `pose: debout`
  en plus. D'accord ?
- **Q4** : un prisme à base carrée (`prisme carre`) n'entre pas : c'est le pavé. D'accord ?

### Décisions de David (2026-11-29)

Q1 à Q4 validées telles que recommandées : bases régulières seulement ; clé à part `pose: debout | couche` ; sans `pose:`, prisme de
5 à 8 côtés debout, prisme triangulaire couché comme avant (et `pose: debout` en plus) ; pas de `prisme carre` (le pavé).

### Fait

- Formes `prisme-<base>`, `prisme-<base>-couche`, `pyramide-<base>` (5 à 8 côtés), `prisme-triangle-debout`,
  `prisme-triangle-rectangle-debout` : la pose est rangée dans la forme, pour que tous les appels à `polyhedronVertices` et
  `solideTopology` restent justes sans paramètre de plus.
- Rendu vu à l'écran (page d'aide `/aide-ecriture/blocs/solide`, WebKit) : trois corrections de cotes après les captures. Hauteur du
  prisme debout contre l'arête verticale la plus à gauche ; prisme triangulaire debout tourné comme le tétraèdre (sommet devant), cotes
  sur la base du haut, hauteur du triangle en renvoi ; triangle rectangle debout : côté du fond coté sur la base du haut.
- Tests : `solide-bases-polygones.test.ts` (41), quatre formes de plus dans `solide-bord-en-butee.test.ts`.

## Outil 107 — assemblage de solides

Sert CM2-099 (« décrire un solide » : compter faces, arêtes, sommets). Leur 6G0-9 montre sept
assemblages à base régulière de 3, 4, 5, 6 ou 8 côtés : prisme + pyramide dessus (ou dessous),
prisme + une pyramide de chaque côté, deux pyramides accolées par leur base, deux troncs de
pyramide accolés par leur grande base, tronc + pyramide. Notre bloc ne dessine qu'un solide.

### Ce que le prof écrit (proposition)

```solide
forme: assemblage hexagone 2
etages: pyramide 2, prisme 3, pyramide 2
```

- `forme: assemblage <base> <côté>` : base **régulière** (`triangle`, `carre`, `pentagone`,
  `hexagone`, `heptagone`, `octogone`), toujours à l'horizontale.
- `etages:` du **bas vers le haut**, 1 à 3 étages :
  - `prisme h` : un étage droit, même base en bas et en haut ;
  - `pyramide h` : ferme le solide en pointe, seulement en **premier** (pointe en bas) ou en
    **dernier** (pointe en haut) ;
  - `tronc h c` : un tronc de pyramide, son autre base a le côté `c`.
- Exemples : `etages: prisme 3, pyramide 2` (prisme surmonté d'une pyramide) ;
  `etages: pyramide 2, pyramide 2` (deux pyramides accolées) ;
  `etages: tronc 1 1, tronc 1 1` avec `forme: assemblage carre 3` (deux troncs accolés par
  leur grande base) ; `etages: tronc 2 1` seul (un tronc de pyramide).

### Comportements

- **Nominal** : l'exemple ci-dessus dessine un « crayon taillé des deux bouts » à six pans,
  arêtes cachées en tirets, que l'élève peut tourner comme les autres solides. Le modèle de
  question (« combien de faces ? ») n'est pas dans ce lot ; la réponse (3 × 6 = 18 faces,
  5 × 6 = 30 arêtes) reste écrite par le prof.
- **Sommets, `marquer:`, `points:`** : comme les autres polyèdres ; `sommets:` nomme étage par
  étage, du bas vers le haut (pointe du bas d'abord, puis chaque base dans le même sens).
- **Limite** : les autres formes ne changent pas.
- **Erreur** :
  - `pyramide` au milieu → « une pyramide ferme le solide : seulement en premier ou en dernier
    étage » ;
  - solide **creux** (un étage plus large que ses voisins vers l'intérieur, ex.
    `etages: tronc 2 1, tronc 2 3`) → refusé : l'élève verrait de fausses arêtes cachées ;
  - deux étages qui n'en font qu'un (tronc puis pyramide sur la même pente) → refusé : « ces
    deux étages forment une seule pyramide » ;
  - `pose:`, `section:`, `cotes:` → refusés sur un assemblage.

### Questions à David

- **Q1** : deux clés (`forme: assemblage hexagone 2` + `etages: …`), ou une seule ligne
  (`forme: prisme hexagone 2 3 + pyramide 2`) ? Je propose les deux clés : chaque étage se lit
  seul, du bas vers le haut.
- **Q2** : trois sortes d'étages seulement (prisme, pyramide, tronc), 3 étages au plus, bases
  régulières de 3 à 8 côtés (le carré compris) ? C'est ce que montre leur 6G0-9.
- **Q3** : pas de `cotes:` sur un assemblage (on y compte faces et arêtes, on n'y mesure rien) ?
- **Q4** : refuser le solide creux plutôt que le dessiner faux ? (Le dessin des arêtes cachées
  ne sait faire que les solides « bombés ».)

### Réponse de David (2026-11-29)

« Je te suis » : Q1 à Q4 comme recommandées (deux clés `forme:` + `etages:` ; prisme, pyramide,
tronc, 3 étages au plus, bases régulières de 3 à 8 côtés ; pas de `cotes:` ; solide creux refusé).

### Fait (branche `feat/outil-solides-plus`)

- Formes `assemblage-<base>` ; `dims` = profil (côté du niveau 0, puis hauteur et côté du haut de
  chaque étage, 0 = pointe) ; `solideTopology(form, dims)` (dims en option, seul l'assemblage en a
  besoin). `polygonSides` ne répond plus que pour un prisme ou une pyramide.
- Correction de la phase 0 : le côté de `forme:` est celui du **bas** ; l'exemple « deux troncs
  accolés » s'écrit `forme: assemblage carre 1` + `etages: tronc 1 3, tronc 1 1`. Une virgule
  suivie d'un chiffre reste un nombre à virgule (`pyramide 1,5`).
- Refus en plus de la phase 0 : un étage seul qui est déjà un solide (« un seul prisme : forme:
  prisme hexagone 2 3 »), un tronc aux deux bases égales.
- Rendu vu à l'écran (page d'aide, WebKit) : 3 exemples et un cas d'erreur ; l'exemple des deux
  troncs passé à une base carrée (le pentagone était illisible).
- Tests : `solide-assemblage.test.ts` (61 : les 7 assemblages de leur 6G0-9 × 6 bases, faces et
  arêtes comptées) ; deux assemblages de plus dans `solide-bord-en-butee.test.ts`.
