---
title: Objectifs de « Couper un solide : la sphère et les sections » (3e)
date: 2027-01-01
status: en cours
---

# Objectifs du chapitre « Couper un solide : la sphère et les sections » (3e)

## Reprendre ici

- **État** : étapes 1 et 2 validées le 2027-01-02. Étape 3 : les 37 modèles sont en prod, en brouillon, rangés (PR #5008,
  migration `20270102103141` appliquée et contrôlée le 2027-01-02).
- **Prochaine action** : après la relecture, corrections éventuelles, simulation de `publier-lot.ts` sur les 4 dossiers, puis étape 4
  (fichier des objectifs).
- **En attente de David** : relire les 37 modèles (validation 3), puis les publier :
  - propriétés (8) : `https://www.chiph.re/dev/modeles?noeud=3~ae67e98f-5588-45e0-a23e-cd6eece43dc8&statut=draft`
  - sections planes (20) : `https://www.chiph.re/dev/modeles?noeud=3~79a5ec75-b67e-4787-87e1-d76e9facf094&statut=draft`
  - boule (9) : `https://www.chiph.re/dev/modeles?noeud=3~17e866a3-f184-4d42-99f1-b928fda1129d&statut=draft`
- **À dire à la relecture** : deux choix reformulés, « une ellipse aplatie » et « un parallélogramme sans angle droit ».
- **Pièges** : `7bb95104` mélange les sections du pavé, du cylindre et de la boule, et sert aux séries : ne pas le découper.
- **Worktree** : aucun (retiré au merge de #5008) ; en rouvrir un depuis `origin/main` pour la suite.

Démarche : skill `/objectifs-chapitre`. Gabarit : trigonométrie, `docs/archive/wip/objectifs-3e-trigonometrie-progress.md`.

## Relevé en prod (2027-01-01)

- Un seul modèle de chapitre de 3e sur ce sujet : `6bb6a024-982b-4a1d-9e96-0790bbdb29e3`, en brouillon, aucune classe liée,
  aucun document, aucun objectif. 17 séries, dont 2 de préparation.
- 4 points du programme, tous attendus : 3-018 (boule et sphère), 3-019 (grands cercles, diamètre), 3-020 (sections),
  3-021 (volume d'une boule).
- 25 modèles de questions publiés reliés à ces points, tous de 3e ; aucun n'est encore dans un objectif.

## Étape 1 : la liste (validée par David le 2027-01-02, telle quelle)

**Reconnaître une sphère et une boule**

1. Distinguer une sphère d'une boule
2. Dire si un point est sur une sphère, à l'intérieur ou à l'extérieur
3. Reconnaître un rayon, un diamètre et un grand cercle d'une sphère
4. Calculer la longueur d'un grand cercle

**Couper un pavé droit ou un cylindre**

5. Reconnaître la forme de la section d'un pavé droit ou d'un cylindre
6. Donner les dimensions de la section d'un pavé droit ou d'un cylindre
7. Calculer l'aire d'une section
8. Calculer la largeur de la section d'un cylindre coupé parallèlement à son axe

**Couper une boule**

9. Reconnaître la section d'une boule par un plan
10. Calculer le rayon de la section d'une boule
11. Calculer la distance entre le centre d'une boule et le plan qui la coupe
12. Résoudre un problème avec la section d'une boule

**Calculer le volume d'une boule**

13. Calculer le volume d'une boule
14. Calculer le volume d'une demi-boule ou d'un solide qui en contient une
15. Calculer un volume de boule en litres
16. Résoudre un problème avec le volume d'une boule

### Points du programme

| Objectifs | Points (3-) |
| --------- | ----------- |
| 1, 2      | 018         |
| 3, 4      | 019         |
| 5 à 12    | 020         |
| 13 à 16   | 021         |

- Les 4 points sont couverts. « Réaliser » une section (3-020) ne l'est qu'en partie : l'élève la reconnaît et donne ses
  dimensions, il ne la dessine pas.
- Pas d'objectif, faute de point du programme de 3e : aire d'une sphère ; retrouver le rayon à partir du volume (racine cubique) ;
  effet d'un agrandissement sur un volume.

## Étape 2 : les deux paquets

Un modèle à créer est dans les deux paquets, sauf mention contraire : « Me tester » cache le coup de pouce.

**Reconnaître une sphère et une boule : validé par David le 2027-01-02.** 8 modèles à créer.

1. Distinguer une sphère d'une boule
   - M'entraîner et me tester, à créer, mêmes deux choix (« une sphère », « une boule ») : O1a, des objets (bulle de savon, balle de
     ping-pong, bille d'acier, orange) ; O1b, un ensemble de points décrit par une phrase ou par OM = r, OM ⩽ r.
2. Dire si un point est sur une sphère, à l'intérieur ou à l'extérieur
   - M'entraîner : `6bcb3535`, O2a, O2b.
   - Me tester, à créer, mêmes trois choix : O2a, le rayon est donné ; O2b, le diamètre est donné (piège : comparer OM au diamètre).
3. Reconnaître un rayon, un diamètre et un grand cercle d'une sphère
   - M'entraîner : `cd756e21`, O3a, O3b.
   - Me tester, à créer : O3a, un segment est un rayon, un diamètre ou ni l'un ni l'autre (piège : deux points de la sphère non alignés
     avec le centre) ; O3b, un cercle tracé sur la sphère est un grand cercle ou non (piège : tout cercle de la sphère).
4. Calculer la longueur d'un grand cercle
   - M'entraîner : `3d996f57`, O4a, O4b.
   - Me tester, à créer, même énoncé, arrondie au dixième : O4a, le rayon est donné ; O4b, le diamètre est donné (pièges : 2π × diamètre,
     aire du disque).

Pas pris : `d9609e00` (carte de cours), `a8ce09fb` (vrai ou faux de cours) : ils restent dans leur série.
`6bcb3535` et `cd756e21` mélangent plusieurs questions et servent aux séries : pas découpés. Le bloc `solide` ne place pas de point
sur une boule : les points de O2 et de O3a sont décrits par l'énoncé.

**Couper un pavé droit ou un cylindre : validé par David le 2027-01-02.** 11 modèles à créer. Figure donnée, sauf O8b.

5. Reconnaître la forme de la section d'un pavé droit ou d'un cylindre
   - M'entraîner : `7bb95104`, O5a, O5b, O5c.
   - Me tester, à créer, mêmes choix (rectangle, disque, ellipse, parallélogramme) : O5a, pavé coupé parallèlement à une face (piège :
     le parallélogramme vu en perspective) ; O5b, cylindre coupé perpendiculairement à son axe (piège : l'ellipse vue en perspective) ;
     O5c, cylindre coupé parallèlement à son axe.
6. Donner les dimensions de la section d'un pavé droit ou d'un cylindre
   - M'entraîner : `7bb95104`, `6bffab1b`, O6a, O6b, O6c.
   - Me tester, à créer : O6a, pavé, longueur et largeur (pièges : une autre face, la distance du plan) ; O6b, cylindre coupé
     perpendiculairement à l'axe, rayon ; O6c, cylindre coupé par un plan qui contient l'axe, hauteur et largeur (piège : rayon au lieu
     du diamètre).
7. Calculer l'aire d'une section
   - M'entraîner : `56ea5a2b`, O7a, O7b, O7c.
   - Me tester, à créer, mêmes trois coupes : O7a, pavé ; O7b, disque, arrondie au dixième (piège : longueur du cercle) ; O7c,
     rectangle qui contient l'axe (piège : rayon × hauteur).
8. Calculer la largeur de la section d'un cylindre coupé parallèlement à son axe
   - M'entraîner : `6bffab1b`, `33d2af21`, O8a, O8b.
   - Me tester, à créer : O8a, figure et rayon donnés, résultat entier (piège : la demi-largeur) ; O8b, sans figure, diamètre donné,
     arrondie au dixième.

Pas pris : `9018bbe4` (carte de cours), `c727b4b7` (vrai ou faux de cours) : ils restent dans leur série.

**Couper une boule : validé par David le 2027-01-02.** 9 modèles à créer.

9. Reconnaître la section d'une boule par un plan
   - M'entraîner et me tester, à créer, mêmes quatre choix (un disque de même rayon que la boule, un disque plus petit, un seul point,
     le plan ne coupe pas la boule) : O9a, le plan passe à une distance du centre plus petite que le rayon, ou par le centre ; O9b, la
     distance est égale au rayon ou plus grande. Rayon ou diamètre donné au hasard (piège : comparer la distance au diamètre).
10. Calculer le rayon de la section d'une boule
    - M'entraîner : `d4ab52f9` (étapes à ranger), `cbf16d31`, `7bb95104`, O10a, O10b.
    - Me tester, à créer : O10a, figure et rayon donnés, résultat entier (pièges : R − d, carrés ajoutés) ; O10b, sans figure, diamètre
      de la boule donné, arrondi au dixième.
11. Calculer la distance entre le centre d'une boule et le plan qui la coupe
    - M'entraîner : `cbf16d31`, `48e489f0`, O11a, O11b.
    - Me tester, à créer : O11a, figure et rayons donnés, résultat entier ; O11b, sans figure, diamètre de la section donné, arrondie au
      dixième.
12. Résoudre un problème avec la section d'une boule
    - M'entraîner : `5f965c4c` (bol), `e3cd2a18` (parallèle terrestre), O12a, O12b, O12c.
    - Me tester, à créer, une seule réponse, la dernière : O12a, hauteur d'eau dans un bol dont on connaît le rayon de la surface
      (piège : donner la distance au centre) ; O12b, aire d'une tranche coupée dans une boule ; O12c, rayon d'un bocal sphérique dont
      on connaît l'ouverture (piège : carrés soustraits).

Pas pris : `2db8bbd2` (carte de cours), `1ab02b1e` (vrai ou faux de cours) : ils restent dans leur série.

**Calculer le volume d'une boule : validé par David le 2027-01-02.** 9 modèles à créer.

13. Calculer le volume d'une boule
    - M'entraîner : `bc10dc8d`, `87f79961`, O13a, O13b.
    - Me tester, à créer : O13a, rayon donné, valeur exacte (pièges : 4/3 oublié, rayon au carré) ; O13b, diamètre donné, arrondi à
      l'unité (piège : le diamètre au cube).
14. Calculer le volume d'une demi-boule ou d'un solide qui en contient une
    - M'entraîner : `bc10dc8d`, `87f79961`, O14a, O14b.
    - Me tester, à créer, arrondi à l'unité : O14a, demi-boule seule (piège : la boule entière) ; O14b, cylindre ou cône surmonté d'une
      demi-boule (pièges : la boule entière, un des deux solides oublié).
15. Calculer un volume de boule en litres
    - M'entraîner : `bc10dc8d`, `936f5f36`, O15a, O15b.
    - Me tester, à créer : O15a, longueur en centimètres ; O15b, longueur en mètres (piège : 1 m³ = 1 000 L).
16. Résoudre un problème avec le volume d'une boule
    - M'entraîner : `85da741b` (boules de glace), `3a22f8b7` (l'eau monte), `87f79961`, O16a, O16b, O16c.
    - Me tester, à créer, une seule réponse, la dernière : O16a, nombre de billes fabriquées avec un bloc de métal fondu (piège :
      arrondir au-dessus) ; O16b, masse d'une boule dont on connaît la masse d'un cm³ ; O16c, volume laissé libre par plusieurs balles
      dans un tube (piège : compter une seule balle).

Pas pris : `338d8581` (carte de cours), `39b74e3b` (cours : la formule) : ils restent dans leur série.
`87f79961` et `bc10dc8d` mélangent boule, demi-boule et litres, et servent aux séries : pas découpés.

Total des quatre groupes : 37 modèles à créer.
