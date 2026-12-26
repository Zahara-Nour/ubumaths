# Chantier `series-3e-trigonometrie` — séries « Je vérifie que j'ai compris », Trigonométrie (3e)

## Reprendre ici

_Mis à jour le 2026-12-15 : chantier clos._

- **État** : chantier clos : 13 séries en prod (11 du bloc + 2 de Préparation), rattachées au modèle, 0 chapitre lié ;
  13 modèles neufs publiés, `22d947f4` complété ; `scripts/series/chapitres/3-trigonometrie.json` (#4150) ; `1044ba78` et
  `9a57f548` en tête de la Préparation « Cosinus et sinus dans un triangle rectangle » de 1re spé (#4152) ·
  **Prochaine action** : aucune · **En attente de David** : rien · **Pièges en cours** : aucun · **Worktree /
  branche** : aucun.

---

## Chapitre (prod, lecture seule, 2026-12-15)

- Modèle de chapitre **« Relier angles et longueurs : la trigonométrie »**, `79ca9a2d-f16c-4677-926a-4f0f1ef474fd`,
  grades `3`, `draft`. Chapitres de classe liés : **0**. Aucune série.
- 2 points reliés, tous deux sur la notion « Trigonométrie du triangle rectangle » (`8809d4ee`, branche « Géométrie ») :
  **3-023** (écrire cos, sin, tan d'un angle), **3-061** (calculer une longueur ou un angle). Sous-notions : « calcul de
  longueurs » (`cb12c9a6`), « calcul d'angles » (`27425ad9`).
- BO : « Connaitre et utiliser les lignes trigonométriques dans le triangle rectangle : cosinus, sinus, tangente » ;
  prolongements (Thalès, polygones réguliers) sans rapport → pas de « Pour aller plus loin ».

## Inventaire (prod, publiés, 2026-12-15)

| Modèle     | Var. | Point | Nœud            | Erreurs prévues                  |
| ---------- | ---- | ----- | --------------- | -------------------------------- |
| `dbd5debf` | 8    | 3-023 | notion          | v4 à v7 (v0 à v3 : choix)        |
| `57c73be1` | 9    | 3-061 | notion          | v4 à v8 ; v0 à v3 sans (doubles) |
| `1e018c93` | 2    | 3-061 | calcul de long. | choix                            |
| `4484919e` | 3    | 3-061 | notion          | toutes                           |
| `ed662be1` | 2    | 3-061 | calcul d'angles | toutes                           |
| `2fd12448` | 6    | 3-061 | notion          | toutes (v5 case 2 : choix)       |

Aucun Cours ni Méthode. Écartés : `b30c4428` (2de, valeurs exactes), modèles de 1re spé (cercle trigonométrique).
Aucun modèle de trigonométrie rangé sous un autre chapitre. Préparation : `22d947f4` (Pythagore, 4e ; v1 à v5 sans
erreur prévue, v3 et v4 retenues → à compléter), `4e98c2d6` (somme des angles, 6e), `44a3062b` v4 (4e), `e75cb1a3`
(arrondir, 6e).

## Découpage et composition (validations 1 et 2, proposées le 2026-12-15)

Données : [`questions/series-3e-trigonometrie-composition.py`](../../wip/questions/series-3e-trigonometrie-composition.py).
Page unique : https://claude.ai/artifact/TgWM2UeB8tN6mWbaz5z4PK

| Partie        | Groupe                     | Notion                              | Types                                       |
| ------------- | -------------------------- | ----------------------------------- | ------------------------------------------- |
| Trigonométrie | Cosinus, sinus et tangente | Trigonométrie du triangle rectangle | Cours · Méthodes · Applications             |
| Trigonométrie | Longueur d'un côté         | calcul de longueurs                 | Méthodes · Applications · Problèmes         |
| Trigonométrie | Mesure d'un angle          | calcul d'angles                     | Cours · Méthodes · Applications · Problèmes |
| Trigonométrie | —                          | Trigonométrie du triangle rectangle | Bilan                                       |

11 séries du bloc + 2 de Préparation, 63 questions et 2 cartes (`--total` du script). **13 modèles à écrire** : C1–C5
(2 cartes), M1–M6, P1 (échelle, toboggan), P2 (pente en %, rampe d'accès).

### Questions posées à David

1. Une partie, trois groupes, rangements ci-dessus, bilan sous la notion ? Recommandation : oui.
2. Groupes « Longueur d'un côté » et « Mesure d'un angle » (« Calculer une longueur » est pris par Thalès) ?
   Recommandation : oui.
3. Couper `57c73be1` (v4–v6 longueurs, v7–v8 angles, v0–v3 écartées) et écarter `dbd5debf` v7 ? Recommandation : oui.
4. Préparation « Le triangle rectangle » (4 q.) et « Calculer avec un quotient » (3 q.), `niveauxPreparation`
   `["4", "6"]`, erreurs prévues ajoutées à `22d947f4` v3, v4 ? Recommandation : oui.
5. Pas de « Pour aller plus loin » ? Recommandation : oui.

### Réponse de David (2026-12-15)

« oui » à la page et aux cinq recommandations : une partie, trois groupes, bilan sous la notion ; groupes « Longueur
d'un côté » et « Mesure d'un angle » ; `57c73be1` coupé (v0 à v3 écartées), `dbd5debf` v7 écartée ; Préparation en
deux séries, `niveauxPreparation` `["4", "6"]`, erreurs prévues de `22d947f4` v3, v4 dans le lot ; pas de « Pour aller
plus loin ».

Vérifié après coup : « Échelle contre un mur » (`b14419e7`, 3e) est un problème de Pythagore (point 3-009, racine
carrée), pas un double de P1.

## Lot des modèles : phase 0 (validée le 2026-12-15)

13 modèles neufs, en brouillon, `grades: ['3']`, un point de 3e par modèle. Titres vérifiés absents de la prod.
**Formes** : Cours = 2 cartes (`courseCard`, chacune un modèle à part, non évaluable) et vrai/faux ou choix ;
Méthodes = choix **simple** de la démarche, sans calcul, ou étapes à ranger ; Problèmes = cases avec unité et figure
(bloc `figure`, « pas à l'échelle »). Chaque variation a un coup de pouce. **Énoncés** (enonces-redaction.md) :
phrase à trou au lieu d'une question (« Le côté adjacent à l'angle $\widehat{ABC}$ est … ») ; aucune consigne commune
ne s'applique (énoncés à figure, pas de formule seule) : la consigne reste dans l'énoncé, à l'impératif, avec un point.
**Erreurs prévues** : trois par case à écrire (P1, P2), vraies erreurs d'élèves, avec leur message, vérifiées sur
tous les tirages (aucune ne tombe sur la bonne réponse, deux erreurs d'une case jamais égales) ; les cases à choix,
vrai/faux et étapes n'en ont pas (le générateur les refuse) : le piège de chaque option va dans la correction.
**Rangement** = nœud du point ou sous-notion de sa notion (les deux points sont sur la notion) ; question d'accès :
personne ne lit rien de neuf (brouillons, visibles des seuls admin et prof).

**A. Cosinus, sinus et tangente · Cours** (3-023, notion « Trigonométrie du triangle rectangle »)

1. C1 « Carte : cosinus, sinus et tangente dans le triangle rectangle » : hypoténuse en face de l'angle droit ; côté
   adjacent (il touche l'angle, ce n'est pas l'hypoténuse), côté opposé (en face) ; cos = adjacent/hypoténuse,
   sin = opposé/hypoténuse, tan = opposé/adjacent (« CAH SOH TOA ») ; figure ABC rectangle en A, angle en B, côtés
   coloriés ; pour l'angle en C, adjacent et opposé s'échangent.
2. C2 « Cours : hypoténuse, côté adjacent, côté opposé » : choix simple sur la figure, 3 var. (côté adjacent à
   l'angle B ; côté opposé à l'angle C ; l'hypoténuse), triangle tourné et lettres tirées. ×2
3. C3 « Cours : vrai ou faux sur cosinus, sinus et tangente » : 4 var. (cos d'un angle aigu < 1 : vrai ; tan d'un
   angle aigu < 1 : faux ; adjacent à B = opposé à C : vrai ; tan = adjacent/opposé : faux). ×2

**B. Cosinus, sinus et tangente · Méthodes** (notion « Trigonométrie du triangle rectangle »)

1. M1 « Méthode : les étapes pour écrire le cosinus d'un angle » : 4 étapes à ranger (angle droit → hypoténuse ;
   l'angle → son côté adjacent ; choisir le rapport ; écrire le quotient). ×1 — 3-023
2. M2 « Méthode : quel rapport relie ces deux côtés ? » : choix simple, 3 var. (adjacent et hypoténuse → cosinus ;
   opposé et hypoténuse → sinus ; opposé et adjacent → tangente ; pièges : les deux autres rapports, Pythagore). ×2 — 3-061

**C. Longueur d'un côté · Méthodes** (3-061, « calcul de longueurs »)

1. M3 « Méthode : Pythagore ou trigonométrie ? » : choix simple, 3 var. (deux côtés, on cherche le troisième →
   Pythagore ; un angle aigu et un côté, on cherche un côté → trigonométrie ; deux côtés, on cherche un angle →
   trigonométrie ; piège : Thalès). ×2
2. M4 « Méthode : les étapes pour calculer une longueur par la trigonométrie » : 5 étapes à ranger (côtés repérés
   par rapport à l'angle ; rapport qui contient AB et BC ; cos B = AB/BC ; AB = BC × cos B ; calcul en degrés,
   arrondi). ×1

**D. Longueur d'un côté · Problèmes** (3-061, « calcul de longueurs »)

1. P1 « Problème : l'échelle et le toboggan » : une case avec unité, 2 var. — échelle de L m contre un mur, angle
   a° avec le sol : hauteur atteinte (L × sin a), arrondie au centimètre ; toboggan de hauteur h, angle a° avec le
   sol : longueur de la glissière (h ÷ sin a). Erreurs : cos au lieu de sin ; × au lieu de ÷ (ou l'inverse) ;
   calculatrice en radians. ×2

**E. Mesure d'un angle · Cours** (3-061, « calcul d'angles »)

1. C4 « Carte : calculer un angle avec la calculatrice » : rapport des deux côtés connus, sa valeur, touche
   cos⁻¹ / sin⁻¹ / tan⁻¹ (seconde ou shift), mode degrés ; les deux angles aigus ont pour somme 90° ; exemple
   cos B = 3/5 = 0,6, B ≈ 53°.
2. C5 « Cours : vrai ou faux sur le calcul d'un angle » : 4 var. (cos B = 0,5 ⇒ B = 60° : vrai ; cos B = 1,2
   possible : faux ; B = 35° ⇒ C = 55° : vrai ; plus l'angle est grand, plus son cosinus est grand : faux). ×2

**F. Mesure d'un angle · Méthodes** (3-061, « calcul d'angles »)

1. M5 « Méthode : de la valeur du cosinus à l'angle » : choix simple, 2 var. (cos B = 0,6 → touche cos⁻¹ ;
   tan B = 1,5 → tan⁻¹ ; pièges : calculer cos(0,6), multiplier par 90, B = 0,6°). ×1
2. M6 « Méthode : les étapes pour calculer un angle par la trigonométrie » : 4 étapes à ranger (côtés repérés ;
   rapport ; sa valeur ; touche inverse en degrés, arrondi). ×1

**G. Mesure d'un angle · Problèmes** (3-061, « calcul d'angles »)

1. P2 « Problème : pente d'une route et rampe d'accès » : 2 var. — route de pente p % (on monte de p m pour 100 m à
   l'horizontale) : angle avec l'horizontale, arrondi au dixième (tan⁻¹) ; rampe de L m le long de la pente pour h m
   de hauteur : angle (sin⁻¹), puis choix « la norme de 5° est-elle respectée ? ». Erreurs (case de l'angle) : cos⁻¹
   ou sin⁻¹ au lieu de tan⁻¹ (et l'inverse) ; p pris pour l'angle (ou h/L non passé par la touche inverse) ; rapport
   renversé. ×2

**H. Modèle publié à compléter** (`export-question-templates.ts`, puis `update-published-questions.ts` lancé par David)

1. `22d947f4` « Calculer une longueur avec Pythagore » (4e), v3 (BC, arrondie au dixième) et v4 (AB, arrondie au
   dixième) : racine oubliée ; somme au lieu de différence (v4) ou différence au lieu de somme (v3) ; AB + AC.

Bilan : C2, C3, M2, M3, P1, C5, M5, P2 (un exemplaire chacun), avec les 8 de l'existant validés à la composition.

## Journal

- 2026-12-15 : chapitre retrouvé, 2 points, 6 modèles de 3e et 5 de Préparation exportés et lus variation par
  variation, `question:specs` sur chacun ; découpage et composition publiés sur une seule page.
- 2026-12-15 : découpage, composition et les 5 recommandations validés (« oui ») ; phase 0 du lot proposée.
- 2026-12-15 : phase 0 du lot validée (« oui ») ; worktree ouvert pour le lot.
- 2026-12-15 : lot écrit (`questions/series-3e-trigonometrie.py`, `questions/series-3e-trigonometrie-publies.py`) ;
  `question:specs` vert sur les 14 fichiers, sans avertissement sur les variations retenues ; erreurs prévues de P1,
  P2 et `22d947f4` vérifiées sur tous les tirages ; simulation `create-questions` (13 à créer, 0 refus) et du lot
  `trigonometrie-erreurs-3` (59/65 sur le contenu actuel) ; rendu vu (aperçu admin, page à cocher) : verso de C1 trop
  large sur téléphone, les trois rapports passés sur trois lignes. PR #4143 mergée.
- Écarts à la phase 0 (dits à David) : P2 v0, au dixième, tan⁻¹(100/p) = cos⁻¹(p/100) et sin⁻¹ ≈ tan⁻¹ → erreurs
  cos⁻¹, pourcentage pris pour l'angle, radians ; P2 v1 : cos⁻¹, tan⁻¹ (tirages où il diffère), radians ;
  `22d947f4` v4 : « BC − AC » au lieu de « AB + AC » (AB est cherché).
- 2026-12-15 : fichier des séries essayé en local (chapitre « Trigonométrie (essai) » de la classe JADE, lié au vrai
  modèle ; 13 brouillons publiés en local) : 13 enregistrées, rattachées, publiées ; relance vide ; page du chapitre
  vue côté prof, 0 erreur de console.
- 2026-12-15 : 13 brouillons créés en prod par David ; migration de rangement (PR #4148), seule en attente au
  `db push --dry-run`, appliquée par David ; vérifié en prod : 5 sous la notion (3-023 ×4, 3-061 ×1), 3 sous « calcul
  de longueurs », 5 sous « calcul d'angles » (3-061). Relecture demandée.
- 2026-12-15 : relecture validée par David (« je valide ») ; 13 modèles publiés (`publier-lot --publier`), `22d947f4`
  complété (`update-published-questions --lot trigonometrie-erreurs-3 --publier`), par David. Fichier des séries
  simulé contre la prod (13 prêtes, 0 refus), écrit en prod par David : 13 enregistrées, 13 rattachées, 0 chapitre lié
  ; vérifié en prod (11 typées avec notion et partie, 2 dans la section Préparation). #4150 mergée. Chantier clos.
