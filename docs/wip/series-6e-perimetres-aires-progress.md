# Chantier `series-6e-perimetres-aires` — séries « Je vérifie que j'ai compris », périmètres et aires (6e)

## Reprendre ici

_Mis à jour le 2026-12-15, fichier des séries prêt._

- **État** : 30 brouillons rangés en prod (#4109) et relus par David ; fichier des séries généré
  (`series-6e-perimetres-aires-fichier.py` → `scripts/series/chapitres/6-perimetres-et-aires.json`, 21 séries,
  154 items dont 5 cartes) et essayé en local (21 enregistrées, relance vide, page vue, 0 erreur) · **Prochaine
  action** : après la publication, simulation contre la prod (55 refus « pas publié » seulement avant), puis
  `creer-series-chapitre --publier` (David), vérifications, PR · **En attente de David** : `publier-lot --dir
scripts/questions/6e-series-perimetres-aires --publier` · **Pièges en cours** : P1–P4 rangés sous « Longueurs »,
  série « Problèmes de longueurs » gardée sous « Périmètres » (rangement du groupe validé) ; 0 chapitre de classe
  lié · **Worktree / branche** : `../ubumaths-wt-series-6e-perimetres-aires-fichier`,
  `feat/series-6e-perimetres-aires-fichier`.

---

## Chapitre (prod, lecture seule, 2026-12-14)

- Modèle de chapitre **« Faire le tour et couvrir : périmètres et aires »**, `d0300d34-8947-4454-82ea-350ec8423009`,
  grades `6`, `draft`. Chapitres de classe liés : **0**. Aucune série rattachée. Six sections, dont « Préparation ».
  Nom court du niveau : « 6e ».
- 12 points reliés : 6-144 (périmètre du carré), 6-199 (du rectangle), 6-145 (périmètre du disque proportionnel au
  diamètre), 6-146 (formule), 6-147 (calcul), 6-148 (figures composées), 6-149 (problèmes de longueurs), 6-150
  (conversions d'aire), 6-151, 6-200 (formules de l'aire du carré, du rectangle), 6-152, 6-201 (calculs).
- Arbre : 6-144, 6-199 → « Grandeurs et mesures › Périmètres › carré / rectangle » ; 6-145 à 6-147 → « Périmètres ›
  disque » (`29609fdb`) ; 6-148 → « Périmètres » (`390f3077`) ; 6-149 → « Longueurs » (`d73c0be5`) ; 6-150 → « Aires ›
  unités et conversions » (`918e4a82`) ; 6-151, 6-152 → « Aires › carré » ; 6-200, 6-201 → « Aires › rectangle ». Nœud
  commun « Grandeurs et mesures » (`101154f4`), trop large : deux parties, Périmètres (`390f3077`) et Aires
  (`8f71054a`), chacune avec son bilan.
- BO (`cycle-3/6-grandeurs.md`, « Les longueurs », « Les aires ») : ni démonstration, ni algorithme, ni
  approfondissement. Les formules « s'installent progressivement », première sensibilisation au calcul littéral :
  substituer une valeur à une lettre. Automatismes des longueurs (préfixes, convertir en mètre) : **aucun point de 6e,
  aucun modèle de 6e** → pris en Préparation (modèle de CM1). L'aire du disque et les aires de figures composées sont
  de 5e.

## Inventaire (prod, publiés, 2026-12-14)

22 modèles de 6e publiés sur les 12 points, lus variation par variation (export dans le scratchpad) ; un seul
brouillon, `3a7a5711` (2026-09, doublon de `059e3fc9`). **Aucun Cours** au sens carte, mais des « À savoir » à
formule ou à phrase (c26b4d4c, 0d55c1de, 533bb8d0, 6aef6255, ccb4f5e5, 4343af4c v2 v4, 57720668) ; **aucune Méthode** ;
6-149 n'a qu'un modèle (côté d'un carré d'après son périmètre).

| Point | Modèles publiés (id8, nb de variations)                                                                |
| ----- | ------------------------------------------------------------------------------------------------------ |
| 6-144 | 060086c8 (9, calcul), c26b4d4c (3, formule)                                                            |
| 6-199 | 66f9abbf (9, calcul), 0d55c1de (3, formule)                                                            |
| 6-145 | 4343af4c (4)                                                                                           |
| 6-146 | ccb4f5e5 (4)                                                                                           |
| 6-147 | cfb4c692 (5)                                                                                           |
| 6-148 | 60f165a8 (6, figures composées), 8ac28cf5 (3, portions de disque), 84648b3b (3, comparer sans mesurer) |
| 6-149 | 00e255ee (7)                                                                                           |
| 6-150 | 82748db8 (8, conversions), 57720668 (4, relations m², dm², cm²)                                        |
| 6-151 | 533bb8d0 (3, formule), 9f33998e (7, côté d'après l'aire)                                               |
| 6-152 | 01e205ed (9)                                                                                           |
| 6-200 | 6aef6255 (3, formule), 3e3c05d6 (3, rectangles accolés), 059e3fc9 (7, largeur d'après l'aire)          |
| 6-201 | 36b7d2e8 (3, quadrillage), 7a8294a4 (3, aire et périmètre), fdd849f5 (12)                              |

Aussi : 9c9c7081 (CM2 et 6e, comparer des aires sans mesurer). Les vieux modèles (060086c8, 66f9abbf, 01e205ed,
fdd849f5, 00e255ee, 9f33998e, 059e3fc9) ont 7 variations qui ne changent que l'unité, de mm à km, sans erreur
prévue : une seule retenue (cm), les variations récentes (figure, décimaux) en ont.

**Erreurs prévues** (`question:specs --file` sur l'export, variations depuis 1) : 12 modèles retenus ont des cases
sans erreur prévue — liste dans `ERREURS_A_ECRIRE` du fichier de composition (dont 4 de CM1 : d6633d24, 3a6017c8,
da2e705f, 31d64c00). Les cases à choix n'en prennent pas.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-14)

Données : [`questions/series-6e-perimetres-aires-composition.py`](questions/series-6e-perimetres-aires-composition.py)
(séries, modèles × quantité, variations retenues, à écrire, notes, erreurs à écrire, écartés ; `python3` le fichier
donne les comptes). Page à cocher par série : https://claude.ai/artifact/9JJvyo3CMSwYMtt9MHpD6u (capacité `db`).

| Partie      | Groupes · types (rangement)                                                                                                                                                                        | Séries | À écrire |
| ----------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ | -------- |
| Périmètres  | Périmètre du carré et du rectangle C M A (Périmètres) · Périmètre du disque C M A (disque) · Périmètres de figures composées M A (Périmètres) · Problèmes de longueurs P (Périmètres) · Bilan (24) | 10     | 15       |
| Aires       | Mesurer une aire C A (Aires) · Conversions d'aire C M A (unités et conversions) · Aire du carré et du rectangle C M A (Aires) · Problèmes d'aires P (Aires) · Bilan (21)                           | 10     | 15       |
| Préparation | Périmètres et aires au CM1 et au CM2 : a43667e9 v1 · 3a6017c8 v2, v4 · da2e705f ×2 (v1, v4, v5) · 31d64c00 v1, v2 · 087df1a4                                                                       | 1      | 0        |

21 séries, **149 questions**. **30 modèles à écrire** (`grades: ['6']`) : 4 cartes, 5 vrai/faux, 13 Méthodes (choix
de la démarche), 1 Application (conversions m² ↔ cm², aucun modèle de 6e ne saute une unité), 7 Problèmes (portail,
roue, ruban, unités mélangées ; carrelage, peinture, prix d'un terrain). Tous les groupes ont un nom de groupe (le
nœud seul afficherait « disque » ou « Périmètres » en minuscule ou en double avec la partie).

### Questions posées à David

1. Découpage et composition : oui ? Recommandation : oui.
2. « Problèmes de longueurs » rangé sous **Périmètres** (et non « Longueurs », où est le point 6-149) : ce sont des
   problèmes de périmètre, et le bilan de la partie reste sous « Périmètres » ? Recommandation : oui.
3. Modèles de CM1 dans les séries de 6e (d6633d24 : côté manquant d'après le périmètre, en Applications et
   Problèmes), donc `niveauxAcceptes: ["CM1"]` ? Recommandation : oui.
4. Préparation « Périmètres et aires au CM1 et au CM2 », `niveauxPreparation: ["CM1", "CM2"]`, avec les conversions
   de longueurs (automatisme de 6e sans point ni modèle de 6e) ? Recommandation : oui.
5. Erreurs prévues des 12 modèles publiés retenus (dont 4 de CM1) dans ce chantier, phase 0 à part ? Recommandation :
   oui.

### Réponse de David (2026-12-14)

« je valide » : composition validée ; **2. oui** (« Problèmes de longueurs » rangé sous Périmètres) ; **3. oui**
(`niveauxAcceptes: ["CM1"]`, d6633d24) ; **4. oui** (Préparation « Périmètres et aires au CM1 et au CM2 »,
`niveauxPreparation: ["CM1", "CM2"]`) ; **5. oui** (erreurs prévues des 12 modèles publiés dans ce chantier).

## Lot des modèles : phase 0 (proposée le 2026-12-14)

30 modèles neufs, en brouillon, `grades: ['6']`, un point de 6e par modèle, rangés sous le nœud de leur groupe
(« Périmètres », « disque », « Aires », « unités et conversions »). Formes : **Cours** = 4 cartes (`courseCard`, chacune
un modèle à part, non évaluable) et 5 vrai/faux ; **Méthodes** = choix **simple** de la démarche, sans calcul ;
**Applications et Problèmes** = saisie, avec **trois erreurs prévues par case** (message au tutoiement, spec
`incorrect`, aucune ne coïncide avec la bonne réponse sur les tirages). Chaque variation a un coup de pouce et une
correction ; le piège de chaque mauvaise option d'un choix est expliqué dans la correction (une case à choix ne prend
pas d'erreur prévue). Titres libres en prod (vérifié le 2026-12-14 ; « Problème : la roue de vélo » est pris, d'où
P2). Question d'accès : personne ne lit rien de neuf (brouillons, visibles des seuls admin et prof).

**A. Périmètre du carré et du rectangle** (nœud « Périmètres »)

1. C1 Carte « Cours : le périmètre d'une figure, du carré et du rectangle » : longueur du contour ; P = 4 × c ;
   P = 2 × (L + l) ; longueurs dans la même unité ; figure — 6-199.
2. C2 « Cours : vrai ou faux sur le périmètre du carré et du rectangle », 3 var. : rectangle de L cm sur l cm, périmètre
   L + l cm (faux) ; carré de côté c, périmètre 4 × c (vrai, c tiré) ; « un périmètre peut s'écrire en cm² » (faux) —
   6-199. ×2
3. M1 « Méthode : la même unité avant le périmètre d'un rectangle » : rectangle de a m sur b cm (tirés) ; écrire les deux
   longueurs dans la même unité (pièges : ajouter a et b ; multiplier a par b ; garder les deux unités) — 6-199.
4. M2 « Méthode : le côté d'un carré d'après son périmètre » : diviser par 4 (pièges : ÷ 2 ; × 4 ; − 4) — 6-144.
5. M3 « Méthode : la largeur d'un rectangle d'après son périmètre » : P ÷ 2, puis retirer L (pièges : P − L ; P ÷ 4 ;
   P ÷ 2 seulement) — 6-199.

**B. Périmètre du disque** (nœud « disque »)

6. C3 Carte « Cours : le périmètre d'un disque » : P = π × D = 2 × π × R ; proportionnel au diamètre, coefficient
   π ≈ 3,14 ; valeur exacte (12π cm) ou approchée (≈ 37,7 cm) ; « périmètre du cercle » toléré ; figure — 6-146.
7. M4 « Méthode : le périmètre d'un disque d'après son rayon » : 2 × π × R, ou doubler R puis π × D (pièges : π × R ;
   π × R × R ; 2 × R) — 6-147.
8. M5 « Méthode : périmètre d'un disque, valeur exacte ou approchée », 2 var. : « valeur exacte » → garder π
   (n π cm) ; « avec π ≈ 3,14 » → multiplier par 3,14 (pièges : remplacer π par 3 ; écrire 3,14 dans une valeur
   exacte ; arrondir le diamètre d'abord) — 6-147.
9. M6 « Méthode : périmètre d'un disque plus grand, sans π » : un disque a un périmètre de p cm, un autre a un diamètre
   k fois plus grand (p, k tirés) ; multiplier p par k (pièges : ajouter k ; × k × k ; impossible sans le diamètre) —
   6-145.

**C. Périmètres de figures composées** (nœud « Périmètres »)

10. M7 « Méthode : quelles longueurs compter dans un périmètre » : figure (rectangle et demi-disque accolés) ; seulement
    les morceaux du contour (pièges : tous les segments tracés ; les deux périmètres ajoutés ; le contour et le segment
    intérieur) — 6-148.
11. M8 « Méthode : le périmètre d'un demi-disque » : moitié de π × D, plus D (pièges : moitié de π × D seulement ;
    π × D + D ; π × D ÷ 2 + R) — 6-148.

**D. Problèmes de longueurs** (nœud « Périmètres », point 6-149)

12. P1 « Problème : une clôture avec un portail » : terrain L m sur l m, portail de p m ; grillage = 2 × (L + l) − p.
    Erreurs : 2 × (L + l) (portail pas retiré) ; L + l − p (demi-tour) ; 2 × (L + l) − 2p (portail retiré deux fois).
13. P2 « Problème : la distance parcourue par une roue » : diamètre D cm, n tours, π ≈ 3,14, réponse en m. Erreurs :
    3,14 × D ÷ 100 (n oublié) ; n × 3,14 × (D ÷ 2) ÷ 100 (π × R au lieu de π × D) ; n × 3,14 × 2D ÷ 100 (2 × π × D).
14. P3 « Problème : le ruban d'une boîte ronde » : couvercle de diamètre D cm, ruban tout autour plus n cm pour le nœud.
    Erreurs : 3,14 × D (nœud oublié) ; 2 × 3,14 × D + n ; 3,14 × D ÷ 2 + n.
15. P4 « Problème : la bordure d'un cadre » : cadre rectangulaire a m sur b cm, bordure en cm. Erreurs : 2 × (a + b)
    (unités mélangées) ; 100a + b (moitié du tour) ; 2 × (10a + b) (1 m = 10 cm).

**E. Mesurer une aire** (nœud « Aires »)

16. C4 Carte « Cours : l'aire d'une surface et ses unités » : place occupée ; comparer sans mesurer (superposer,
    découper et recoller) ; 1 cm², 1 dm², 1 m² ; compter les carreaux de 1 cm ; aire et périmètre ne varient pas
    ensemble ; figure — 6-150.
17. C5 « Cours : vrai ou faux sur l'aire d'une surface », 3 var. : même aire ⇒ même périmètre (faux) ; découper et
    recoller garde l'aire (vrai) ; 1 m² est l'aire d'un carré de 1 m de côté (vrai, unité tirée) — 6-150. ×2

**F. Conversions d'aire** (nœud « unités et conversions »)

18. C6 Carte « Cours : convertir des aires » : 1 m² = 100 dm² ; 1 dm² = 100 cm² ; 1 cm² = 0,01 dm² ; 1 dm² = 0,01 m² ;
    × 100 ou ÷ 100 d'une unité à la suivante ; tableau à deux colonnes par unité — 6-150.
19. C7 « Cours : vrai ou faux sur les conversions d'aire », 3 var. : 1 m² = 10 dm² (faux) ; 1 dm² = 0,01 m² (vrai) ;
    1 m² = 10 000 cm² (vrai) — 6-150. ×2
20. M9 « Méthode : convertir des aires, multiplier ou diviser », 2 var. (vers une unité plus petite ; plus grande) :
    × 100 ou ÷ 100 (pièges : × 10 ou ÷ 10 ; le sens inverse ; × 1 000) — 6-150.
21. M10 « Méthode : convertir des m² en cm² » : × 100 deux fois, donc × 10 000 (pièges : × 100 ; × 1 000 ; ÷ 10 000) —
    6-150.
22. A1 « Convertir des aires en sautant une unité », 2 var. : a m² en cm² (× 10 000), erreurs × 100, × 1 000,
    ÷ 10 000 ; b cm² en m² (décimal, ÷ 10 000), erreurs ÷ 100, ÷ 1 000, × 10 000 — 6-150. ×2

**G. Aire du carré et du rectangle** (nœud « Aires »)

23. C8 Carte « Cours : l'aire du carré et du rectangle » : A = c × c ; A = L × l ; même unité ; cm × cm donne des cm² ;
    figure — 6-200.
24. C9 « Cours : vrai ou faux sur l'aire du carré et du rectangle », 3 var. : aire d'un carré de c cm = 4 × c cm²
    (faux, c tiré) ; l'aire d'un rectangle s'écrit en cm (faux) ; doubler la longueur double l'aire (vrai) — 6-200. ×2
25. M11 « Méthode : aire ou périmètre ? », 3 var. (moquette → aire ; plinthes → périmètre ; peinture d'un mur → aire) —
    6-201. ×2
26. M12 « Méthode : la même unité avant l'aire d'un rectangle » : rectangle a m sur b cm (pièges : a × b ; convertir
    le résultat en m² ; ajouter les longueurs) — 6-201.
27. M13 « Méthode : un côté d'après l'aire », 2 var. : largeur d'un rectangle = A ÷ L (pièges : A − L ; A ÷ 2 ; A × L) ;
    côté d'un carré = le nombre qui multiplié par lui-même donne A (pièges : A ÷ 4 ; A ÷ 2 ; A) — 6-200.

**H. Problèmes d'aires** (nœud « Aires »)

28. P5 « Problème : carreler une pièce » : pièce L m sur l m, dalles carrées de 50 cm (4 par m²) ; nombre de dalles.
    Erreurs : L × l (aire seule) ; 2 × (L + l) × 4 (périmètre) ; L × l × 2 (2 dalles par m²) — 6-201.
29. P6 « Problème : peindre un mur » : mur L m sur h m, porte a m sur b m, un pot pour 10 m² ; 2 cases. Aire : L × h
    (porte pas retirée), L × h + a × b, 2 × (L + h) − … (périmètre). Pots (aire tirée non multiple de 10) : arrondi
    au-dessous ; aire ÷ 10 non arrondie ; pots de la porte comprise — 6-201.
30. P7 « Problème : le prix d'un terrain » : terrain L m sur l m, prix p € le m². Erreurs : 2 × (L + l) × p
    (périmètre) ; (L + l) × p ; L × l (prix oublié) — 6-201.

Bilans : chaque neuf évaluable (cartes exclues) y entre une fois : partie 1 → C2, M1 à M8, P1 à P4 ; partie 2 → C5,
C7, C9, M9 à M13, A1, P5 à P7.

## Erreurs prévues des modèles publiés : phase 0 (proposée le 2026-12-14)

12 modèles repris, **25 cases** sans erreur prévue (variations depuis 1). Trois erreurs par case, message au
tutoiement, spec `incorrect`, parcourues sur les tirages : une erreur qui coïncide avec la bonne réponse sur un tirage
est remplacée ou retirée (raison au journal). Ensuite : export, `update-published-questions.ts` en simulation, lancé
par David.

- **060086c8 v2** (périmètre d'un carré de côté a cm) : 2a ; a × a (l'aire) ; a + 4.
- **66f9abbf v2** (périmètre d'un rectangle c × d) : c + d ; c × d (l'aire) ; 2c + d.
- **00e255ee v2, v4** (côté d'un carré de périmètre P) : P ÷ 2 ; P × 4 ; P − 4.
- **d6633d24 v1, v2** (côté manquant d'un triangle, d'un quadrilatère) : somme des côtés connus ; P + somme ; P − un
  seul côté. **v3** (autre côté d'un rectangle) : P − a ; P ÷ 2 ; P − 2a.
- **cfb4c692 v1** (π × D) : π × D ÷ 2 ; 2 × π × D ; 3 × D. **v2** (rayon R) : π × R ; π × R × R ; 2 × R.
- **4343af4c v1** (périmètre approché d'un disque k fois plus grand) : ajouter l'écart des diamètres ; diviser au lieu
  de multiplier ; le périmètre de départ. **v3** (périmètre ÷ diamètre ≈ 3,14) : D ÷ P ; P − D ; P × D arrondi.
- **60f165a8 v1** (figure en L) : segment intérieur compté ; côtés manquants oubliés ; périmètre du grand rectangle.
  **v2, v3** (avec demi-disques) : diamètre compté en trop ; π × D entier au lieu de la moitié ; π × R ÷ 2.
- **9f33998e v2** (côté d'un carré d'aire A) : A ÷ 4 ; A ÷ 2 ; A.
- **059e3fc9 v2** (largeur = A ÷ L) : A − L ; A ÷ 2 ; A × L.
- **3a6017c8 v2, v4** (CM1, périmètre d'un polygone) : un côté oublié ; un côté compté deux fois ; (v4, quadrillage)
  carreaux de la figure comptés au lieu des côtés.
- **da2e705f v1, v4, v5** (CM1, conversions de longueurs) : un rang de trop ; un rang de moins ; × au lieu de ÷ ; (v4,
  v5) a km b m → a + b ; a × 100 + b.
- **31d64c00 v1, v2** (CM1-CM2, aire en carreaux) : périmètre compté ; demi-carreaux comptés entiers ; une ligne
  oubliée.

### Question posée à David

Phase 0 du lot (30 modèles neufs) et des erreurs prévues (12 modèles publiés) : oui ? Recommandation : oui.

### Réponse de David (2026-12-14)

« oui » : phase 0 du lot et des erreurs prévues validée.

## Lot écrit (2026-12-14)

Trois agents en parallèle : générateurs `questions/series-6e-perimetres-aires-a.py` (Périmètres, C1–C3, M1–M8, P1–P4),
`-b.py` (Aires, C4–C9, M9–M13, A1, P5–P7), `-erreurs.py` (publiés). Sorties `scripts/questions/6e-series-perimetres-aires/`
(30), `…-erreurs/` (11), instantané `…-publies/` (12), lot `perimetres-aires-erreurs-6`.

- `question:specs` vert sur les 41 fichiers ; aucune erreur prévue n'égale la bonne réponse : tous les tirages parcourus
  (3 959 pour P1–P4, A1 et P5–P7 énumérés, 64 211 pour les publiés).
- `create-questions` simulé contre la prod : 30 à créer, 0 en base. Essai en base locale : 30 créés ; aperçus de C6,
  P2, P6, M7, A1 vus (0 erreur de console). Le tableau de conversion de C6 : unité placée au-dessus de la colonne des
  unités (elle était au-dessus de la colonne vide de chaque paire).
- Simulation `update-published-questions --lot perimetres-aires-erreurs-6` : 11 cibles, 66 specs neuves (rouges sur
  la prod actuelle, comme prévu). `check:incremental` : 0 erreur.

Écarts avec la phase 0 (règle « une erreur qui coïncide est remplacée ») :

- **M5** (π ≈ 3,14) : piège « 3,14 dans une valeur exacte » remplacé par son inverse, « garder π » ; diamètre décimal
  tiré pour que « arrondir le diamètre » ait un sens. **M7** : piège « tous les segments » écrit « les quatre côtés
  AB, BC, CD, DA » (sinon identique à « contour et segment intérieur »).
- **M9** (vers une unité plus grande) : « × 1 000 » devient « ÷ 1 000 ». **P5** : l'énoncé ne dit pas « 4 dalles par
  m² » (le coup de pouce le fait trouver). **P6** : les deux dimensions de la porte sont tirées (avec une porte fixe,
  4 tirages seulement). **C9, M13** : côté 4 exclu (4 × 4 = 4 × 4).
- Publiés, erreurs remplacées car égales à la bonne réponse sur un tirage : 060086c8 v2 (a × a → 3a), 66f9abbf v2
  (a × b → a + 2b), cfb4c692 v2 (π R² → 4 π R), 4343af4c v1 (÷ k → k × d), 60f165a8 v1 (périmètre du grand rectangle,
  toujours égal → L × H), 059e3fc9 v2 (A ÷ 2 → A recopiée), 3a6017c8 v4 (carreaux de la figure → carreaux du bord).
- **9f33998e v2** (côté d'un carré d'aire A) gardé **sans erreur prévue** : A ÷ 4, A ÷ 2 et A recopiée égalent la
  réponse pour a = 4, 2, 1 ; le modèle sort du lot (11 modèles, 22 cases). Le journal annonçait 25 cases, la liste en
  comptait 23.

## Brouillons et rangement (2026-12-15)

- `create-questions --publier` (David) : 30 brouillons créés, ids commités sur la branche de rangement.
- `update-published-questions --lot perimetres-aires-erreurs-6 --publier` (David) : 11 modèles modifiés, relus en prod
  (3 à 18 erreurs prévues chacun, toujours publiés).
- `migration-rangement.ts` a d'abord refusé 19 brouillons : leur `noeud` était la notion (« Périmètres », « Aires »)
  alors que le point est sur une sous-notion (carré, rectangle, unités et conversions) ou sur « Longueurs » (6-149).
  Chaque brouillon est rangé sous le nœud de son point. Les générateurs de `docs/wip/questions/` gardent l'ancien nœud
  (sans effet : les fichiers du dossier font foi).
- PR #4109 : ids + migration ; test `migrations-rangement-tags` vert ; security-auditor sans finding bloquant.
- Question d'accès : David d'accord (aucun accès nouveau). Migration appliquée en prod ; 30 brouillons rangés sur le
  nœud de leur point, 30 tags (vérifié en lecture).

## Fichier des séries (2026-12-15)

- Générateur `questions/series-6e-perimetres-aires-fichier.py` (bilan : existants + chaque neuf évaluable de la
  partie ×1). 21 séries, 154 items : les 149 questions de la composition + 5 cartes de cours (comptées 0 par elle).
- Essai local : vrai modèle de chapitre (même id que la prod) ; chapitre d'essai `6a96e000-…-0000000010c2` dans la
  classe NOELIE, lien, `source_id` de sa « Préparation » ; 30 neufs publiés en local (SQL). 21 séries enregistrées,
  rattachées, publiées ; relance : rien. `pnpm voir --ordi` côté prof : Préparation dans sa section, deux parties,
  bilans en fin de partie, tableau du prof, 0 erreur de console.
- Simulation contre la prod avant publication : 55 refus, tous « pas publié (draft) ».
