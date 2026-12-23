# Chantier `series-4e-espace` — séries « Je vérifie que j'ai compris », pyramides et cônes (4e)

## Reprendre ici

_Mis à jour le 2026-12-23 : 18 modèles publiés, séries essayées en local, à créer en prod._

- **État** : 18 modèles publiés en prod (vérifié) ; `4-espace.json` : simulation prod 16 séries prêtes, 0 refus ;
  essai local : 16 créées et rattachées, relance sans écriture, page du chapitre vue (0 erreur de console)
- **Prochaine action** : après la création en prod, vérifier (16 séries, 16 rattachements), commiter le fichier avec
  ses ids, PR, `pr:merger`, clôture (journal d'année, préparations à revoir des niveaux suivants)
- **En attente de David** : `creer-series-chapitre.ts --fichier …/4-espace.json --publier` (chemins absolus du worktree)
- **Pièges** : bloc `patron` sans cône (patron du cône à dessiner en `figure`) ; cône plat refusé (hauteur > 0,5 × rayon)
- **Worktree** : `../ubumaths-wt-series-4e-espace-fichier`, branche `feat/series-4e-espace-fichier`

---

Skill `series-chapitre`, niveau `4`, chapitre 15 (le dernier) du [journal d'année](quatrieme-progress.md).

## Chapitre (prod, lecture seule, 2026-12-23)

- Modèle de chapitre **« Construire en pointe : pyramides et cônes »**, `c29f19a2-13fb-497d-b161-4f466c49135f`, `draft`.
  Chapitres de classe liés : **0**.
- 4 points reliés, aucun nœud archivé :

| Point        | Contenu                                    | Nœud                                       |
| ------------ | ------------------------------------------ | ------------------------------------------ |
| 4-027        | Reconnaître pyramide et cône de révolution | propriétés `ae67e98f` (Solides)            |
| 4-028        | Représentations des solides                | perspective cavalière `5becbd79` (Solides) |
| 4-029, 4-076 | Volume d'une pyramide, d'un cône           | pyramide et cône `9d1e864d` (Volumes)      |

- Nœud commun de la partie 1 : Solides `e567352e`.
- BO (`cycle-4/4-espace.md`) : ni démonstration ni algorithme ; prolongement : pyramide du Louvre, pyramides égyptiennes.

## Inventaire (prod, publiés, 2026-12-23)

`question:specs` : tous verts. Aucun Cours (hors choix de formule) ni Méthode de 4e. Numéros de variation depuis 0.

| Modèle     | Var. | Point | Contenu                                                                  | Sans erreur prévue |
| ---------- | ---- | ----- | ------------------------------------------------------------------------ | ------------------ |
| `0ea43bcd` | 5    | 4-027 | Reconnaître une pyramide, un cône                                        | v3 (3 cases)       |
| `235df57a` | 6    | 4-028 | Passer d'une représentation à l'autre                                    | v4, v5 (2 cases)   |
| `6a770d04` | 8    | 4-029 | Volume d'une pyramide                                                    | v2, v4, v5         |
| `35002b15` | 7    | 4-076 | Volume d'un cône                                                         | v2, v4             |
| `58f04074` | 7    | 4-034 | Pythagore dans un solide ; v5 cône, v6 pyramide, réservées à ce chapitre | —                  |

## Découpage et composition (validations 1 et 2, proposés le 2026-12-23)

Données : [`questions/series-4e-espace-composition.py`](questions/series-4e-espace-composition.py) (`--total`).
Page unique : https://claude.ai/artifact/N8oHweF5WrUswHGFxdRSkK

| Partie                     | Groupe                | Notion                | Types                                       |
| -------------------------- | --------------------- | --------------------- | ------------------------------------------- |
| Reconnaître et représenter | Pyramide et cône      | propriétés            | Cours · Applications                        |
| Reconnaître et représenter | Dessins et patrons    | perspective cavalière | Cours · Méthodes · Applications             |
| Reconnaître et représenter | —                     | Solides               | Bilan (8)                                   |
| Calculer un volume         | Volume d'une pyramide | pyramide et cône      | Cours · Méthodes · Applications · Problèmes |
| Calculer un volume         | Volume d'un cône      | pyramide et cône      | Cours · Méthodes · Applications · Problèmes |
| Calculer un volume         | —                     | pyramide et cône      | Bilan (13)                                  |

15 séries du bloc et 1 de Préparation, 84 questions et 10 cartes. 18 modèles à écrire : 6 cartes, 4 vrai/faux,
3 Méthodes, 3 Applications, 2 Problèmes.

### Questions posées à David

1. Deux parties, un bilan chacune ? Recommandation : oui.
2. Pythagore dans la pyramide et le cône rangé dans les Problèmes de volume, sans groupe à part ? Recommandation : oui.
3. Préparation « Solides, aire du disque et volumes de 5e » (4 cartes, 5 questions), `niveauxPreparation: ["5"]` ?
   Recommandation : oui.
4. Erreurs prévues de `0ea43bcd` v3, `235df57a` v4 v5, `6a770d04` v2 v4 v5, `35002b15` v2 v4 dans le même lot ?
   Recommandation : oui.

### Réponse de David (2026-12-23)

« oui » : découpage et composition validés tels que proposés sur la page, avec les quatre recommandations (**1.** deux
parties, un bilan chacune ; **2.** Pythagore dans les Problèmes de volume ; **3.** Préparation « Solides, aire du disque et
volumes de 5e », `niveauxPreparation: ["5"]` ; **4.** erreurs prévues des quatre publiés dans le lot).

## Lot des modèles : phase 0 (proposée et validée le 2026-12-23)

18 modèles neufs, en brouillon, `grades: ['4']`, un point de 4e par modèle, rangés sur le nœud de leur point (aucun
archivé) : 4-027 → « propriétés » `ae67e98f` ; 4-028 → « perspective cavalière » `5becbd79` ; 4-029, 4-076 → « pyramide et
cône » `9d1e864d`. Titres libres en prod (vérifiés). Question d'accès : personne ne lit rien de neuf (brouillons,
visibles des seuls admin et prof).

Formes : **Cours** = 6 cartes (`courseCard`, chacune un modèle à part, non évaluable) et 4 vrai/faux, `intent: "course"` ;
**Méthodes** = choix **simple** ou étapes à ranger, sans calcul, `intent: "method"` ; Applications et Problèmes sans
intention. Énoncés : phrases à trou, unité après la case, aucune consigne commune. Choix, vrai/faux et ranger : pas
d'erreur prévue (le piège de chaque option va dans la correction) ; chaque case à écrire en a trois, vérifiées par
script sur tous les tirages (aucune égale à la bonne réponse ni à une autre erreur de la case).

| Id  | Titre                                                           | Point | Variations                                                                                                                                                                                                                                                          |
| --- | --------------------------------------------------------------- | ----- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| C1  | Cours : la pyramide et le cône de révolution                    | 4-027 | carte, deux dessins : base polygone et faces latérales triangulaires ; base disque et surface courbe, triangle rectangle qui tourne                                                                                                                                 |
| C2  | Cours : la hauteur d'une pyramide, d'un cône                    | 4-027 | carte, pyramide régulière et cône dessinés : segment issu du sommet, perpendiculaire à la base ; ni arête latérale, ni génératrice                                                                                                                                  |
| C3  | Cours : vrai ou faux sur la pyramide et le cône                 | 4-027 | 4 : triangle rectangle qui tourne → cône (vrai) ; pyramide à base triangulaire = tétraèdre (vrai) ; [SA], hauteur de la pyramide régulière dessinée (faux) ; autant de sommets que le prisme de même base (faux)                                                    |
| C4  | Cours : dessiner une pyramide, un cône en perspective cavalière | 4-028 | carte : base carrée → parallélogramme ; disque → ovale ; hauteur verticale ; arêtes cachées en pointillés                                                                                                                                                           |
| C5  | Cours : le patron d'une pyramide, d'un cône                     | 4-028 | carte : la base et un triangle par côté ; un disque et une portion de disque (rayon = génératrice, arc = cercle de base)                                                                                                                                            |
| C6  | Cours : vrai ou faux sur les dessins de pyramides et de cônes   | 4-028 | 4 : base carrée dessinée en parallélogramme (vrai) ; base pentagonale, un pentagone et cinq triangles (vrai) ; patron du cône, un disque et un triangle (faux) ; hauteur des triangles du patron = hauteur de la pyramide (faux)                                    |
| M1  | Méthode : dessiner une pyramide, préparer un patron             | 4-028 | 3 : étapes à ranger (base en parallélogramme → centre au croisement des diagonales → hauteur verticale depuis ce centre → arêtes du sommet à la base) ; choix : côté des triangles du patron = arête latérale ; choix : rayon de la portion de disque = génératrice |
| A1  | Patron d'une pyramide ou d'un cône                              | 4-028 | 3 : longueur du contour du patron en étoile, base carrée (case) ; longueur exacte de l'arc du patron d'un cône (case) ; morceaux du patron d'un cône (choix)                                                                                                        |
| C7  | Cours : le volume d'une pyramide                                | 4-029 | carte : aire de la base × hauteur ÷ 3, le tiers du prisme ; mêmes unités                                                                                                                                                                                            |
| C8  | Cours : vrai ou faux sur le volume d'une pyramide               | 4-029 | 4 : même aire de base et même hauteur, même volume (vrai) ; hauteur doublée, volume doublé (vrai) ; côté de la base carrée doublé, volume doublé (faux : × 4) ; h, hauteur d'une face latérale (faux)                                                               |
| M2  | Méthode : volume d'une pyramide                                 | 4-029 | 3 : étapes à ranger ; choix : quelle longueur est la hauteur (dessin) ; choix : calcul de la hauteur, volume et aire de la base connus (3 × V ÷ B)                                                                                                                  |
| A2  | Retrouver une longueur d'une pyramide                           | 4-029 | 2 : hauteur (volume, aire de la base) ; côté de la base carrée (volume, hauteur)                                                                                                                                                                                    |
| P1  | Problème : pyramide du Louvre, tour et tente                    | 4-029 | 3 : volume de la pyramide du Louvre (35 m, 21,6 m → 8 820 m³) ; tour, pavé et toit en pyramide ; tente dont on connaît l'arête latérale, la demi-diagonale et l'aire de la base : hauteur puis volume (2 cases)                                                     |
| C9  | Cours : le volume d'un cône                                     | 4-076 | carte : π × r² × h ÷ 3, le tiers du cylindre ; h, pas la génératrice ; valeur exacte, valeur approchée                                                                                                                                                              |
| C10 | Cours : vrai ou faux sur le volume d'un cône                    | 4-076 | 4 : trois cônes pour remplir le cylindre (vrai) ; rayon doublé, volume × 4 (vrai) ; h, longueur de la génératrice (faux) ; rayon 3 cm, hauteur 5 cm, 45π cm³ (faux : 15π)                                                                                           |
| M3  | Méthode : volume d'un cône                                      | 4-076 | 3 : étapes à ranger, diamètre donné (rayon → aire du disque → multiplier cette aire par la hauteur → diviser ce produit par 3) ; choix : rayon et génératrice connus, chercher d'abord la hauteur ; choix : calcul de la hauteur, volume et rayon connus            |
| A3  | Retrouver une longueur d'un cône                                | 4-076 | 2 : hauteur (volume kπ, rayon) ; rayon (volume kπ, hauteur)                                                                                                                                                                                                         |
| P2  | Problème : cornet, verre et tas de sable                        | 4-076 | 3 : contenance d'un cornet au mL près ; eau versée d'un cône dans un verre cylindrique de même rayon : hauteur atteinte ; tas de sable, rayon et génératrice connus : hauteur, puis volume exact (2 cases)                                                          |

**Écarts à la composition** (annoncés à David) :

- **P2** v1 : le sablier (volume ÷ débit) demande deux arrondis qui se cumulent ; remplacé par l'eau versée d'un cône dans
  un verre cylindrique de même rayon (le tiers de la hauteur, valeur exacte).
- **M2** v0 : un élève peut convertir la hauteur après avoir calculé l'aire. C'est le **côté de la base** qui est en mm,
  l'aire étant demandée en cm² : écrire le côté en cm → aire de la base en cm² → multiplier cette aire par la hauteur →
  diviser ce produit par 3.

**Erreurs prévues des modèles neufs** :

| Modèle | Case                  | Erreurs prévues                                                                         |
| ------ | --------------------- | --------------------------------------------------------------------------------------- |
| A1 v0  | contour (8 × b)       | tour de la base, 4 × a ; 4 × b, un seul côté par triangle ; 4 × a + 8 × b, plis comptés |
| A1 v1  | arc (2πr)             | π × r², l'aire du disque ; 2π × génératrice ; π × r, diamètre oublié                    |
| A2 v0  | hauteur (3 × V ÷ B)   | V ÷ B, le tiers oublié ; V ÷ B ÷ 3, divisé au lieu de multiplié ; 3 × V, sans ÷ B       |
| A2 v1  | côté (√(3V ÷ h))      | a², racine oubliée ; a² ÷ 2 ; a² ÷ 4, comme un périmètre                                |
| P1 v0  | Louvre                | ÷ 3 oublié ; ÷ 2 ; périmètre de la base au lieu de l'aire                               |
| P1 v1  | tour                  | ÷ 3 oublié pour le toit ; pavé seul ; toit seul                                         |
| P1 v2  | hauteur √(SA² − OA²)  | SA − OA ; SA² − OA², racine oubliée ; SA² + OA²                                         |
| P1 v2  | volume (B × h ÷ 3)    | ÷ 3 oublié ; arête latérale prise pour hauteur ; ÷ 2                                    |
| A3 v0  | hauteur (3k ÷ r²)     | k ÷ r², le tiers oublié ; 3k ÷ r, carré oublié ; 3k, sans ÷ r²                          |
| A3 v1  | rayon (√(3k ÷ h))     | r², racine oubliée ; r² ÷ 2 ; k ÷ h, tiers et racine oubliés                            |
| P2 v0  | cornet (mL)           | ÷ 3 oublié ; diamètre pris pour rayon ; carré oublié                                    |
| P2 v1  | hauteur d'eau (h ÷ 3) | h ; h ÷ 2 ; 3 × h                                                                       |
| P2 v2  | hauteur √(g² − r²)    | g − r ; g² − r², racine oubliée ; g² + r²                                               |
| P2 v2  | volume (πr²h ÷ 3)     | ÷ 3 oublié ; génératrice prise pour hauteur ; π oublié                                  |

**Erreurs prévues des publiés de 4e** (`export-question-templates.ts`, puis `update-published-questions.ts` par David) :

| Modèle     | Var.                                  | Erreurs prévues                                                           |
| ---------- | ------------------------------------- | ------------------------------------------------------------------------- |
| `0ea43bcd` | v3 faces (n + 1)                      | n, base oubliée ; n + 2, comme un prisme ; 2n                             |
| `0ea43bcd` | v3 arêtes (2n)                        | n ; n + 1 ; 3n, comme un prisme                                           |
| `0ea43bcd` | v3 sommets (n + 1)                    | n, sommet oublié ; 2n, comme un prisme ; n + 2                            |
| `235df57a` | v4 rectangle du cylindre (2πr)        | 2r, le diamètre ; πr ; πr², l'aire du disque                              |
| `235df57a` | v5 longueur, largeur de la face grise | chacune des deux autres dimensions du pavé ; deux dimensions additionnées |
| `6a770d04` | v2 base rectangle                     | ÷ 3 oublié ; ÷ 2 ; longueur + largeur au lieu de ×                        |
| `6a770d04` | v4 base triangle rectangle            | moitié du triangle oubliée ; ÷ 3 oublié ; les deux oubliés                |
| `6a770d04` | v5 tiers du pavé                      | volume du pavé recopié ; ÷ 2 ; × 3                                        |
| `35002b15` | v2 valeur approchée                   | ÷ 3 oublié ; carré oublié ; π oublié                                      |
| `35002b15` | v4 tiers du cylindre                  | volume du cylindre recopié ; ÷ 2 ; × 3                                    |

Tirages des neufs restreints pour garder les erreurs distinctes ; dans les publiés, un `{{if}}` remplace l'erreur qui
coïncide (r = 2 : πr² = 2πr) par une autre vraie erreur.

## Journal

- 2026-12-23 : chapitre retrouvé (4 points, 0 classe liée), inventaire, découpage et composition proposés.
- 2026-12-23 : découpage et composition validés par David (« oui »), recommandations comprises.
- 2026-12-23 : phase 0 du lot proposée (18 neufs, 4 publiés à compléter) ; titres et nœuds vérifiés en prod.
- 2026-12-23 : phase 0 validée par David (« oui »), écarts P2 et M2 compris.
- 2026-12-23 : lot écrit (`questions/series-4e-espace.py`, `questions/series-4e-espace-erreurs.py`) ; erreurs contrôlées
  sur tous les tirages, specs vertes sans avertissement ; les 44 variations vues à l'écran (énoncés, versos, corrections),
  les figures aussi en largeur de téléphone. Repris après l'écran : A1 dit que le patron n'est pas à l'échelle.
- Précision à la phase 0 : gardes des publiés, `235df57a` v4 (r = 2), v5 (p + h = l) et `35002b15` v2 (r = 3) : l'erreur
  qui en vaudrait une autre reprend la première de la case.
- 2026-12-23 : 18 brouillons créés et 4 publiés complétés en prod par David ; migration de rangement écrite (18 rangés,
  0 refus), prouvée rouge puis verte.
- 2026-12-23 : `security-auditor` sans point bloquant ; PR #4500 mergée ; `db:migrate` (seule migration en attente) ;
  rangement vérifié en prod (18 modèles, 18 points, tous en brouillon).
