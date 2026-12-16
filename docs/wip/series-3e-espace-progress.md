# Chantier `series-3e-espace` — séries « Je vérifie que j'ai compris », Sphère et sections (3e)

## Reprendre ici

_Mis à jour le 2026-12-16 : 17 séries écrites en prod, PR du fichier ouverte._

- **État** : 21 modèles publiés ; 17 séries enregistrées et rattachées au modèle de chapitre par David
  (`creer-series-chapitre --publier`), relance vide ; ids commités dans `scripts/series/chapitres/3-espace.json` ·
  **Prochaine action** : après le merge de la PR du fichier, § 6 du skill (finir : journal d'année, Préparations
  des autres années, versement du journal) · **En attente de David** : rien ·
  **Worktree / branche** : `../ubumaths-wt-series-3e-espace-fichier`, `feat/series-3e-espace-fichier`.

---

## Chapitre (prod, lecture seule, 2026-12-16)

- Modèle de chapitre **« Couper un solide : la sphère et les sections »**, `6bb6a024-982b-4a1d-9e96-0790bbdb29e3`,
  grades `3`, `draft`. Chapitres de classe liés : **0**. Aucune série.
- 4 points reliés :

| Point | Contenu                                                              | Nœud                       | Notion (parent)    |
| ----- | -------------------------------------------------------------------- | -------------------------- | ------------------ |
| 3-018 | Définir la boule et la sphère                                        | propriétés `ae67e98f`      | Solides `e567352e` |
| 3-019 | Définir les grands cercles et le diamètre d'une sphère               | propriétés `ae67e98f`      | Solides            |
| 3-020 | Sections de pavé (∥ face), de cylindre (∥ ou ⊥ à l'axe), d'une boule | sections planes `79a5ec75` | Solides            |
| 3-021 | Volume d'une boule de rayon donné                                    | boule `17e866a3`           | Volumes `773d6f5c` |

- BO (`cycle-4/3-espace.md`) : prolongements historiques (Archimède, 2/3 du cylindre ; les cinq polyèdres réguliers).
  Les automatismes de la rubrique (reconnaître les solides, volumes de pyramide et de cône, patrons) ne sont pas des
  points du chapitre.

## Inventaire (prod, publiés, 2026-12-16)

Export dans le scratchpad (`export-question-templates.ts`), variations depuis 0.

| Modèle     | Niv. | Var. | Point | Contenu                                                    | Sans erreur prévue (cases) |
| ---------- | ---- | ---- | ----- | ---------------------------------------------------------- | -------------------------- |
| `6bcb3535` | 3    | 2    | 3-018 | Boule ou sphère ? (position de M ; définition) — choix     | — (choix)                  |
| `cd756e21` | 3    | 3    | 3-019 | Diamètre ↔ rayon ; rayon d'un grand cercle ; Terre (choix) | v0, v1                     |
| `7bb95104` | 3    | 5    | 3-020 | Sections : pavé, cylindre ⊥ et ∥ (choix) ; boule (cases)   | v3                         |
| `87f79961` | 3    | 6    | 3-021 | Volume d'une boule (exact, arrondi, diamètre, demi, boîte) | v0 à v4                    |
| `0761124d` | 5    | 4    | 5-050 | Volume d'un cube ou d'un pavé                              | v1 (Préparation)           |
| `47971d3d` | 5    | 3    | 5-053 | Volume d'un cylindre, valeur exacte                        | v0, v1 (Préparation)       |
| `6a770d04` | 4    | 8    | 4-029 | Volume d'une pyramide                                      | v1, v3 (Préparation)       |
| `35002b15` | 4    | 7    | 4-076 | Volume d'un cône                                           | v1, v3 (Préparation)       |
| `22d947f4` | 4    | 11   | —     | Calculer une longueur avec Pythagore                       | — (v0 choix ; v3, v4 ok)   |

Aucun Cours ni Méthode de 3e. Aucun modèle de ces notions rangé sous un autre chapitre. Sphère de Tle spé (équation)
hors de portée.

## Découpage et composition (validations 1 et 2, proposées le 2026-12-16)

Données : [`questions/series-3e-espace-composition.py`](questions/series-3e-espace-composition.py).
Page unique : https://claude.ai/artifact/9oLxLah26NcM3bo377qMV3

| Partie                    | Groupe                          | Notion          | Types                                       |
| ------------------------- | ------------------------------- | --------------- | ------------------------------------------- |
| Sphère, boule et sections | Sphère et boule                 | propriétés      | Cours · Applications                        |
| Sphère, boule et sections | Sections du pavé et du cylindre | sections planes | Cours · Méthodes · Applications             |
| Sphère, boule et sections | Section d'une boule             | sections planes | Cours · Méthodes · Applications · Problèmes |
| Sphère, boule et sections | —                               | Solides         | Bilan (13 q.)                               |
| Volume d'une boule        | Volume d'une boule              | boule           | Cours · Méthodes · Applications · Problèmes |
| Volume d'une boule        | —                               | boule           | Bilan (7 q.)                                |

15 séries du bloc + 2 de Préparation (« Volumes du collège », « Pythagore pour une longueur », niveaux 4 et 5) :
69 questions, cartes comptées 0 (`--total` du script). **21 modèles à écrire** : C1–C8 (4 cartes), M1–M4, A1–A5,
P1–P4. **7 publiés à compléter** (erreurs prévues) : voir `COMPLETER` dans le script.

### Questions posées à David

1. Deux parties et leurs groupes, rangements ci-dessus (bilan de la partie 1 sous « Solides ») ? Recommandation : oui.
2. Pas de Méthodes pour « Sphère et boule », pas de Problèmes pour les sections du pavé et du cylindre ?
   Recommandation : oui.
3. P1 (rayon d'un parallèle de la Terre) se sert du cosinus du chapitre 11 : le garder ? Recommandation : oui.
4. Pas de « Pour aller plus loin » (Archimède déjà dans `87f79961` v5 et la carte C7) ? Recommandation : oui.
5. Préparation en deux séries, `niveauxPreparation` `["4", "5"]`, `niveauxAcceptes` vide, erreurs prévues des publiés
   repris dans le lot ? Recommandation : oui.

### Réponse de David (2026-12-16)

« oui », en réponse aux cinq recommandations : deux parties, rangements du tableau ; pas de Méthodes pour « Sphère et
boule », pas de Problèmes pour les sections du pavé et du cylindre ; P1 (cosinus) gardé ; pas de « Pour aller plus
loin » ; Préparation en deux séries, `niveauxPreparation` `["4", "5"]`, `niveauxAcceptes` vide, erreurs prévues des
publiés dans le lot.

## Lot des modèles : phase 0 (validée le 2026-12-16)

21 modèles neufs, en brouillon, `grades: ['3']`, un point de 3e par modèle, rangés sur le nœud de leur point (les
quatre points sont sur leur nœud : 3-018, 3-019 → « propriétés » ; 3-020 → « sections planes » ; 3-021 → « boule »).
Titres vérifiés absents de la prod. **Formes** : cartes (`courseCard`, chacune un modèle à part), vrai/faux et choix
simple en Cours ; Méthodes = choix **simple** sans calcul, ou étapes à ranger ; Applications et Problèmes = une case.
Figures par le bloc `solide` (boule et sa section, pavé, cylindre) ; A3 et P2 par une coupe plane (bloc `figure`).
Chaque variation a un coup de pouce. **Énoncés** (enonces-redaction.md) : phrase à trou plutôt qu'une question ; la
consigne d'un problème est dans l'énoncé, à l'impératif, avec un point ; aucune consigne commune ne s'applique (pas de
formule seule). **Erreurs prévues** : trois par case à écrire, vraies erreurs d'élèves, avec leur message, vérifiées
sur tous les tirages (aucune ne tombe sur la bonne réponse, deux erreurs d'une case jamais égales) ; choix, vrai/faux et
étapes n'en ont pas (outil n° 124) : le piège de chaque option va dans la correction. **Question d'accès** : personne
ne lit rien de neuf (brouillons, visibles des seuls admin et prof).

**A. Sphère et boule** (3-018, 3-019, « propriétés »)

1. C1 « Carte : sphère et boule » (3-018) : sphère = points M tels que OM = r ; boule = OM ⩽ r ; diamètre (2r) ; grand
   cercle (centre O, rayon r : l'équateur, un méridien et son opposé) ; figure : boule et un grand cercle.
2. C2 « Cours : vrai ou faux sur la sphère et la boule » (3-019) : 4 var. (la sphère contient les points intérieurs :
   faux ; un grand cercle a le rayon de la sphère : vrai ; tout cercle de la sphère est un grand cercle : faux ; un
   diamètre mesure le double du rayon : vrai). ×2
3. A1 « Longueur d'un grand cercle » (3-019), 2 var. — v0 : sphère de rayon r, valeur exacte (2πr). Erreurs : πr ;
   πr² (l'aire du disque) ; 4πr (le diamètre pris pour le rayon). v1 : ballon de diamètre d, arrondie au dixième de cm
   (πd). Erreurs : πd ÷ 2 ; 2πd ; π(d ÷ 2)².

**B. Sections du pavé et du cylindre** (3-020, « sections planes »)

1. C3 « Carte : sections du pavé et du cylindre » : pavé ∥ à une face → rectangle superposable à la face ; cylindre ⊥ à
   l'axe → disque de même rayon (vu en ellipse) ; ∥ à l'axe → rectangle dont un côté est la hauteur ; trois figures.
2. C4 « Cours : vrai ou faux sur les sections du pavé et du cylindre » : 4 var. (comme à la composition). ×2
3. M1 « Méthode : dimensions d'une section de pavé ou de cylindre » : choix simple, 2 var. (la face parallèle au plan
   donne les dimensions ; la largeur d'une section ∥ à l'axe se trouve par Pythagore). ×2
4. A2 « Aire de la section d'un pavé », 2 var. (plan ∥ à ABCD : l × p ; ∥ à ABFE : l × h ; l, p, h distincts). Erreurs :
   l'aire d'une autre face ; le volume l × p × h ; le périmètre de la section. ×2
5. A3 « Largeur de la section d'un cylindre parallèle à son axe », 1 var. (r, d tirés parmi 5-3, 5-4, 10-6, 10-8, 13-5,
   13-12, 17-8, 17-15 : 2√(r² − d²)). Erreurs : √(r² − d²) (la demi-largeur) ; 2(r − d) ; 2r (le diamètre).

**C. Section d'une boule** (3-020, « sections planes »)

1. C5 « Carte : section d'une boule » : d < R → disque de centre H, R² = d² + r² (triangle OHM rectangle en H) ; d = 0
   → grand cercle ; d = R → un point ; d > R → rien ; figure : boule coupée.
2. C6 « Cours : vrai ou faux sur la section d'une boule » : 4 var. (comme à la composition). ×2
3. M2 « Méthode : le triangle rectangle d'une section de boule » : choix simple, 2 var. (l'hypoténuse est [OM], le
   rayon de la boule ; r² = R² − d²). ×2
4. M3 « Méthode : les étapes pour le rayon d'une section de boule » : 4 étapes à ranger. ×1
5. A4 « Distance du centre au plan d'une section de boule », 1 var. (mêmes triplets : √(R² − r²)). Erreurs : R − r ;
   √(R² + r²) au dixième ; R² − r² sans racine.
6. P1 « Problème : le rayon d'un parallèle terrestre », 2 var. (Terre de rayon 6 371 km ; parallèle 60° Nord : R ×
   cos 60° ≈ 3 186 km ; 30° Nord : ≈ 5 517 km, arrondis au km). Erreurs : R (pris pour un grand cercle) ; R × sin de la
   latitude ; R × latitude ÷ 90 (proportion). 45° écarté : sin et cos y sont égaux, l'erreur tomberait sur la réponse.
7. P2 « Problème : la surface de l'eau dans un bol », 2 var. (bol en demi-boule de rayon R, eau sur une hauteur h,
   (R, h) parmi (5, 1), (5, 2), (10, 2), (10, 4), (13, 1), (13, 8) : √(R² − (R − h)²), entier). Erreurs : √(R² − h²)
   (h prise pour la distance au centre) ; R − h ; R. ×2

**D. Volume d'une boule** (3-021, « boule »)

1. C7 « Carte : volume d'une boule » : V = 4/3 π r³ (le rayon, pas le diamètre) ; valeur exacte ou arrondie ; 1 L =
   1 dm³ = 1 000 cm³ ; Archimède : 2/3 du cylindre qui contient la boule.
2. C8 « Cours : la formule du volume d'une boule » : 4 var. (choix de la formule ; vrai/faux : rayon doublé → volume
   × 8, vrai ; V = 4/3 π d³, faux ; 2/3 du cylindre, vrai). ×2
3. M4 « Méthode : avant et après la formule du volume d'une boule » : choix simple, 3 var. (diamètre → ÷ 2 d'abord ;
   demi-boule → volume ÷ 2 ; litres → cm³ puis ÷ 1 000). ×2
4. A5 « Volume d'une boule en litres ou en cm³ », 2 var. — v0 : boule de rayon r cm (boule de bowling, ballon), en L
   au dixième. Erreurs : le volume en cm³ non converti ; × 1 000 ; 4πr² ÷ 1 000. v1 : bille de rayon r mm, en cm³ au
   centième. Erreurs : le volume en mm³ ; ÷ 100 au lieu de ÷ 1 000 ; 4πr² ÷ 1 000.
5. P3 « Problème : combien de boules de glace ? », 2 var. (bac en pavé ; pot cylindrique ; partie entière de
   V_bac ÷ V_boule, quotient non entier). Erreurs : le quotient arrondi au-dessus ; V_bac ÷ (4 π r²) ; le quotient sans
   le 4/3 (V_bac ÷ π r³).
6. P4 « Problème : l'eau monte dans le verre », 1 var. (bille de rayon r, verre cylindrique de rayon R : hausse =
   4 r³ ÷ (3 R²), au dixième de cm). Erreurs : le volume 4/3 π r³ ; 4 r³ ÷ (3 R) ; 4 r³ ÷ R².

**E. Modèles publiés à compléter** (`export-question-templates.ts`, puis `update-published-questions.ts` lancé par David)

Trois erreurs par case, vérifiées sur tous les tirages, gardées par `{{if}}` là où une erreur égalerait la réponse :

1. `cd756e21` v0 : le nombre recopié ; × 2 au lieu de ÷ 2 (et l'inverse) ; π × le nombre. v1 : la moitié du rayon ;
   le diamètre ; r².
2. `7bb95104` v3 : R − d ; √(R² + d²) au dixième ; R² − d² sans racine.
3. `87f79961` v0, v1, v3 : 4πr² ; πr³ ; 4/3 π d³ (v3) ou 4/3 r³ sans π ; v2 : 4πr² ; πr³ ; 4/3 r³ ; v4 : la boule
   entière ; 4/3 π (r ÷ 2)³ ; 2πr².
4. Préparation : `0761124d` v1 (L + l + h ; L × l ; aire totale) ; `47971d3d` v0, v1 (π r h ; 2 π r h ; π d² h en v1,
   π r² sans h en v0) ; `6a770d04` v1, v3 (sans ÷ 3 ; ÷ 2 au lieu de ÷ 3 ; a² + h en v1, b + h en v3) ; `35002b15` v1,
   v3 (sans ÷ 3 ; π r h ÷ 3 ; π d² h ÷ 3 en v3, π r² ÷ 3 sans h en v1).

## Journal

- 2026-12-16 : chapitre retrouvé (4 points), 10 modèles exportés et lus ; découpage et composition publiés sur une
  seule page.
- 2026-12-16 : découpage, composition et les cinq recommandations validés (« oui ») ; phase 0 du lot proposée.
- 2026-12-16 : phase 0 validée (« je valide ») ; worktree ouvert. Lot écrit
  ([`questions/series-3e-espace.py`](questions/series-3e-espace.py),
  [`questions/series-3e-espace-publies.py`](questions/series-3e-espace-publies.py)) : `question:specs` vert sur les 28
  fichiers, sans avertissement sur les variations retenues ; erreurs prévues vérifiées sur tous les tirages ; contrôle
  par script : seuls `expectedErrors` et les specs ajoutées changent dans les publiés ; simulation `create-questions`
  (21 à créer, 0 refus) et du lot `espace-erreurs-3` (7 à modifier, specs neuves rouges sur le contenu actuel) ; rendu
  vu en local (aperçu admin : boule coupée, pavé, cylindre), 0 erreur de console.
- Écarts à la phase 0 (les tirages faisaient tomber une erreur sur la réponse ou sur une autre erreur) : A1 v0 sans
  r = 4 (r² = 4r) ; A2 sans les pavés où l'aire d'une autre face égale le périmètre ; A3 dessiné par le bloc `solide`
  (cylindre coupé), P2 sans figure ; A5 « ÷ 100 » au lieu de « × 1 000 » (un nombre de 7 chiffres) ; P2 sans (13, 1) ;
  P3 : « diamètre au cube » au lieu de « ÷ 4 π r² » (égal à π r³ pour r = 4), rayons 3 et 4 cm ; P4 : « π gardé » au
  lieu de « sans le 3 » (égal à « rayon sans carré » pour R = 3), R de 4 à 6, r de 2 à 3. Publiés : `87f79961`
  v0, v1, v3 « sans 4/3 », « sans ÷ 3 », « sans π » (4πr² vaut 4/3 π r³ pour r = 3), v2 de même arrondi, v4 « boule
  entière », « quart », « sans ÷ 3 » ; `cd756e21` v1 « longueur du cercle » au lieu de r² ; `47971d3d` v0 « sans
  π » et « diamètre », garde `{{if}}` pour r = 1 ; `6a770d04` « × 3 » au lieu de « sans carré » ; `35002b15` v1
  « × 3 » ; `0761124d` garde `{{if}}` quand L × l = L + l + h.
- Pièges : une liste de valeurs de variable s'écrit `20|24|30` (pas `[20;24;30]`, le tirage échoue en silence) ;
  `frac()` n'existe pas dans les conditions (écrire `x-floor(x)`).
- 2026-12-16 : PR #4184 (lot) mergée ; worktree de rangement ouvert. Composition : `6bcb3535` ×1 (une variation
  retenue) et `7bb95104` ×2 sur v3, v4 (deux) au lieu de ×2 et ×3 : 67 questions au lieu de 69 (`--total`). Générateur
  du fichier des séries essayé en local (copie, ids locaux) : chapitre « Sphère et sections (essai) » de la classe JADE
  lié au vrai modèle ; 17 séries enregistrées, rattachées, publiées ; relance vide.
- 2026-12-16 : 21 brouillons créés en prod par David (ids dans les fichiers). Migration de rangement générée (21 rangés :
  3-018 ×1, 3-019 ×2, 3-020 ×12, 3-021 ×6) ; `migrations-rangement-tags.test.ts` vert avec (823 passés), rouge sans
  (5 échecs). `security-auditor` : aucun finding bloquant, aucun accès gagné ni perdu, 21 ids seuls, additive,
  rollback identique à celui des probabilités ; deux remarques faibles du générateur (`set local lock_timeout` hors
  transaction, rollback sans filtre `archived_at`), rien à faire pour ce lot.
- 2026-12-16 : 21 brouillons créés en prod par David (ids dans les fichiers). Migration de rangement générée (21 rangés :
  3-018 ×1, 3-019 ×2, 3-020 ×12, 3-021 ×6) ; `migrations-rangement-tags.test.ts` vert avec (823 passés), rouge sans
  (5 échecs). `security-auditor` : aucun finding bloquant, aucun accès gagné ni perdu, 21 ids seuls, additive,
  rollback identique à celui des probabilités ; deux remarques faibles du générateur (`set local lock_timeout` hors
  transaction, rollback sans filtre `archived_at`), rien à faire pour ce lot.
- 2026-12-16 : `update-published-questions --lot espace-erreurs-3 --publier` par David : 7 modifiés, relus conformes.
- 2026-12-16 : PR #4187 mergée, `db:migrate` par David ; relecture des 21 brouillons validée (« je valide ») ;
  simulation `publier-lot` : 21 passent le contrôle.
- 2026-12-16 : `publier-lot --publier` par David : 21/21 publiés. Worktree du fichier ouvert ; fichier généré
  (17 séries, 71 items), simulation prod : 17 prêtes, 0 refus ; page du chapitre d'essai local (prof) revue :
  Préparation (2), deux parties, bilans en fin de partie, tableau « Je vérifie », 0 erreur de console.
- 2026-12-16 : `creer-series-chapitre --publier` par David : 17 enregistrées, 17 rattachées, 0 chapitre lié (aucune
  classe de 3e n'a encore ce chapitre) ; relance en simulation : toutes « enregistrée, rattachée ».
