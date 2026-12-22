# Chantier `series-4e-milieux` — séries « Je vérifie que j'ai compris », droite des milieux et cercle circonscrit (4e)

## Reprendre ici

_Mis à jour le 2026-12-21 : chantier fini, 14 séries en prod, journal archivé._

- **État** : fini. 14 modèles neufs publiés, 3 publiés complétés, 14 séries (13 typées en deux parties, 1 de
  Préparation) enregistrées et rattachées au modèle de chapitre (0 chapitre lié) ; fichier
  `scripts/series/chapitres/4-milieux.json` avec ses ids · **Prochaine action** : aucune ; chapitre suivant :
  `/series-chapitre 4` (chapitre 12) · **En attente de David** : rien (proposé : carte C1 en tête de la Préparation
  « Droite des milieux » de Thalès en 3e) · **Pièges** : aucun · **Worktree / branche** : aucun.

---

Skill `series-chapitre`, niveau `4`, chapitre 11 du journal d'année ([quatrieme-progress.md](../../wip/quatrieme-progress.md)).

## Chapitre (prod, lecture seule, 2026-12-21)

- Modèle de chapitre **« Démontrer avec les milieux : droite des milieux et cercle circonscrit »**,
  `202454c5-e192-44c3-a71f-9e31fd5d17d6`, grades `4`, `draft`. Chapitres de classe liés : **0**. Aucune série.
- 4 points reliés : **4-033** (trois théorèmes de la droite des milieux), nœud « droite des milieux » `08368588`
  (Géométrie › Théorème de Thalès) ; **4-036** (triangle rectangle et demi-cercle), **4-037** (centre du cercle
  circonscrit d'un triangle rectangle), **4-038** (rectangles sans équerre), nœud « triangles » `892e4d01`
  (Géométrie › Figures planes).
- Seul nœud commun : « Géométrie » (racine) → deux parties, un bilan chacune.
- BO : aucune démonstration listée ; prolongements : Varignon (démonstration d'Euclide par les aires), repères
  historiques. Aucun point de pensée informatique rattaché → pas d'Algorithmes.

## Inventaire (prod, publiés, 2026-12-21)

| Série visée                  | Publiés                                                                  | Manque                    |
| ---------------------------- | ------------------------------------------------------------------------ | ------------------------- |
| Théorèmes des milieux        | `bdcc75c5` (5 var., 4-033)                                               | Cours, Méthodes, contexte |
| Cercle et triangle rectangle | `75713f0c` (3, 4-036), `f7d802ae` (3, 4-037) ; 5e `a6b11e5f`, `6827dc2a` | Cours, Méthodes           |
| Rectangle sans équerre       | `a95aedfd` (1, 4-038, construction)                                      | Méthodes, application     |

Sans erreur prévue (`question:specs`, numéros depuis 0) : `bdcc75c5` v1, v2, v3 ; `f7d802ae` v1, v2 ; `75713f0c` v2.
Toutes les specs vertes. Écartés : voir `COMPLETER`/`ECARTES` de la composition.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-21)

Données : [`questions/series-4e-milieux-composition.py`](../../wip/questions/series-4e-milieux-composition.py).
Page unique : https://claude.ai/artifact/EBuGUUkqVkW5rgcwMZ29xf

| Partie                       | Groupe                       | Notion             | Types                                       |
| ---------------------------- | ---------------------------- | ------------------ | ------------------------------------------- |
| Droite des milieux           | Théorèmes des milieux        | droite des milieux | Cours · Méthodes · Applications · Problèmes |
| Droite des milieux           | —                            | droite des milieux | Bilan                                       |
| Droite des milieux           | Pour aller plus loin         | droite des milieux | Problèmes (Varignon, hors bilan)            |
| Triangle rectangle et cercle | Cercle et triangle rectangle | triangles          | Cours · Méthodes · Applications · Problèmes |
| Triangle rectangle et cercle | Rectangle sans équerre       | triangles          | Méthodes · Applications                     |
| Triangle rectangle et cercle | —                            | triangles          | Bilan                                       |

14 séries (13 du bloc, 1 de Préparation), 77 questions et 5 cartes (`--total`). **14 modèles à écrire**
(`grades: ['4']`) : 2 cartes (C1, C3), 2 Cours vrai/faux (C2, C4), 4 Méthodes (M1 à M4), 2 Applications (A1, A3),
1 Applications « corde à treize nœuds » (A4), 2 Problèmes (P1, P3), 1 « Pour aller plus loin » (V1). Bilans : 11 et 13
questions.

### Questions posées à David

1. Préparation « Milieu, cercle circonscrit et rectangle » (3 cartes de 6e et 5e, 5 questions de 6e et 5e),
   `niveauxPreparation: ["5", "6"]` ? Recommandation : oui.
2. Erreurs prévues des publiés de 4e repris qui n'en ont pas (`bdcc75c5` v1–v3, `f7d802ae` v1, v2, `75713f0c` v2),
   dans le même lot ? Recommandation : oui.
3. Série « Pour aller plus loin » (Varignon par la droite des milieux, 3 questions, hors bilan) en fin de partie 1 ?
   Recommandation : oui.
4. Deux parties (Droite des milieux ; Triangle rectangle et cercle), faute de nœud commun ? Recommandation : oui.

### Réponse de David (2026-12-21)

« oui » : découpage et composition validés tels que proposés sur la page, recommandations comprises (**1.**
Préparation de 5e et 6e, **2.** erreurs prévues des publiés de 4e repris, **3.** « Pour aller plus loin » Varignon,
**4.** deux parties).

## Lot des modèles : phase 0 (proposée le 2026-12-21)

14 modèles neufs, en brouillon, `grades: ['4']`, un point de 4e par modèle, rangés sur le nœud de leur point (lu en
base : `08368588` « droite des milieux » pour 4-033 ; `892e4d01` « triangles » pour 4-036, 4-037, 4-038). Titres
libres en prod (vérifié). Question d'accès : personne ne lit rien de neuf (brouillons, visibles des seuls admin et
prof).

Formes : **Cours** = 2 cartes (`courseCard`, chacune un modèle à part, non évaluable) et 2 vrai/faux, `intent:
"course"` ; **Méthodes** = choix **simple** ou étapes à ranger, sans calcul, `intent: "method"`. Énoncés : phrases à
trou, consigne commune seulement quand l'énoncé n'est qu'une formule (aucun cas ici), `$$…$$` seulement en fin de
phrase. Figures : bloc `figure` (milieux codés, angle droit marqué), lettres tirées comme dans `bdcc75c5`. Les cases
choix, vrai/faux et ranger n'ont pas d'erreur prévue (le piège de chaque option va dans la correction) ; chaque case
numérique en a trois, vérifiées sur tous les tirages (aucune égale à la bonne réponse ni à une autre erreur de la
case ; sinon gardée par un `{{if}}`).

| Id  | Titre                                                        | Point | Variations                                                                                                                                   |
| --- | ------------------------------------------------------------ | ----- | -------------------------------------------------------------------------------------------------------------------------------------------- |
| C1  | Cours : la droite des milieux                                | 4-033 | carte : les trois théorèmes (milieux → parallèle ; milieux → moitié ; milieu + parallèle → milieu), à quoi sert chacun                       |
| C2  | Cours : vrai ou faux sur la droite des milieux               | 4-033 | 4 : parallèle au troisième côté (vrai) ; le double (faux) ; toute droite par un milieu (faux) ; milieu + parallèle → milieu (vrai)           |
| M1  | Méthode : quel théorème des milieux ?                        | 4-033 | 3, choix : prouver un parallélisme ; calculer MN ; ce qu'il faut savoir de plus pour prouver que N est un milieu                             |
| M2  | Méthode : rédiger avec la droite des milieux                 | 4-033 | 2, étapes à ranger (données, propriété, conclusion) : (MN) // (BC) ; N milieu de [AC]                                                        |
| A1  | Le triangle des milieux                                      | 4-033 | 2 : périmètre du triangle des milieux (côtés de ABC donnés) ; périmètre de ABC (celui des milieux donné)                                     |
| P1  | Problème : la droite des milieux en situation                | 4-033 | 3 : largeur d'un étang (2d) ; écartement d'un escabeau (2c) ; traverse d'une charpente (L ÷ 2)                                               |
| V1  | Problème : le parallélogramme des milieux                    | 4-033 | 3 : nature de IJKL (choix) ; périmètre de IJKL = AC + BD ; diagonales perpendiculaires → rectangle (choix)                                   |
| C3  | Cours : triangle rectangle et cercle circonscrit             | 4-036 | carte : centre = milieu de l'hypoténuse, rayon = moitié, médiane = moitié ; réciproque (demi-cercle)                                         |
| C4  | Cours : vrai ou faux sur le triangle rectangle et son cercle | 4-036 | 4 : centre au milieu de l'hypoténuse (vrai) ; au sommet de l'angle droit (faux) ; demi-cercle → rectangle (vrai) ; rayon = hypoténuse (faux) |
| M3  | Méthode : cercle ou Pythagore pour prouver un angle droit ?  | 4-036 | 3, choix : trois longueurs → réciproque de Pythagore ; A sur le cercle de diamètre [BC] → demi-cercle ; OA = OB = OC → cercle                |
| A3  | La médiane issue de l'angle droit                            | 4-037 | 2 : AM connaissant BC ; BC connaissant AM                                                                                                    |
| P3  | Problème : voir un segment sous un angle droit               | 4-036 | 2 : distance au milieu de la façade (L ÷ 2) ; longueur AB vue sous un angle droit depuis C (Pythagore, triplets entiers)                     |
| M4  | Méthode : construire un rectangle sans équerre               | 4-038 | 3 : étapes à ranger de la construction ; choix « pourquoi l'angle en B est droit » ; choix « diagonales égales de même milieu »              |
| A4  | La corde à treize nœuds                                      | 4-038 | 2 : choix du triangle 3-4-5 ; distance entre les marques 3k et 4k (5k)                                                                       |

Pièges des options : ceux de la composition (`questions/series-4e-milieux-composition.py`).

**Erreurs prévues des modèles neufs** (cases numériques) :

| Modèle | Case                             | Erreurs prévues                                                   |
| ------ | -------------------------------- | ----------------------------------------------------------------- |
| A1     | v0 périmètre des milieux         | a + b + c (recopié) ; 2(a + b + c) ; a ÷ 2 + b + c (un seul côté) |
| A1     | v1 périmètre de ABC              | p (recopié) ; p ÷ 2 ; 4p                                          |
| P1     | v0 largeur de l'étang (2d)       | d ; d ÷ 2 ; 4d                                                    |
| P1     | v1 écartement de l'escabeau (2c) | c ; c ÷ 2 ; 4c                                                    |
| P1     | v2 traverse (L ÷ 2)              | L ; 2L ; L ÷ 4                                                    |
| V1     | v1 périmètre de IJKL (p + q)     | 2(p + q) ; (p + q) ÷ 2 ; (p + q) ÷ 4                              |
| A3     | v0 AM (BC ÷ 2)                   | BC ; 2BC ; BC ÷ 4                                                 |
| A3     | v1 BC (2AM)                      | AM ; AM ÷ 2 ; 4AM                                                 |
| P3     | v0 distance au milieu (L ÷ 2)    | L ; 2L ; L ÷ 4                                                    |
| P3     | v1 AB = √(d² + e²)               | d + e ; d² + e² (racine oubliée) ; e − d                          |
| A4     | v1 distance (5k)                 | 7k (somme) ; 25k² (carré sans racine) ; 12k (toute la corde)      |

**Erreurs prévues des publiés de 4e** (`export-question-templates.ts`, puis `update-published-questions.ts` par
David) :

| Modèle                   | Var. | Erreurs prévues                                     |
| ------------------------ | ---- | --------------------------------------------------- |
| `bdcc75c5` MN = BC ÷ 2   | v1   | BC (recopié) ; 2BC ; BC ÷ 4                         |
| `bdcc75c5` BC = 2MN      | v2   | MN (recopié) ; MN ÷ 2 ; 4MN                         |
| `bdcc75c5` AN = AC ÷ 2   | v3   | AC (recopié) ; 2AC ; AC ÷ 4                         |
| `f7d802ae` rayon         | v1   | BC (le diamètre) ; 2BC ; BC ÷ 4                     |
| `f7d802ae` Pythagore → r | v2   | BC (le diamètre) ; (AB + AC) ÷ 2 ; (AB² + AC²) ÷ 2  |
| `75713f0c` AC            | v2   | √(BC² + AB²) ; BC − AB ; BC² − AB² (racine oubliée) |

## Journal

- 2026-12-21 : chapitre retrouvé (4 points, 0 classe liée), inventaire, découpage et composition proposés (page à
  cocher). Journal d'année : chapitre 11 en cours.
- 2026-12-21 : composition validée (« oui ») ; phase 0 du lot proposée (14 neufs, 3 publiés à compléter).
- 2026-12-21 : phase 0 validée (« oui »). Worktree `series-4e-milieux` ; générateurs `questions/series-4e-milieux.py` et
  `-erreurs.py` (sur la branche) ; 14 neufs (122 specs) et 3 publiés complétés (18 specs ajoutées, seuls
  `expectedErrors` et specs changent), 0 souci sur tous les tirages ; simulations prod : 14 à créer, 3 à modifier ;
  essai local : 14 brouillons, 5 aperçus sans erreur de console. Écart à la phase 0 : quatre messages d'erreur disent
  les segments en mots (« la façade », « le côté opposé à C ») au lieu de `$[AB]$`, que le juge réécrit. PR #4408.
- 2026-12-21 : David crée les 14 brouillons en prod et complète les 3 publiés (`--lot milieux-erreurs-4 --publier`,
  vérifié : 6 cases, 10 + 20 + 12 specs). Ids et migration de rangement (test d'intégration vert) ajoutés à #4408 ;
  conflit avec `main` dans la liste des lots de `update-published-questions.ts` (lot `statistiques-erreurs-5`, les deux
  gardés) ; #4408 mergée. En attente en prod : notre migration et `20261221163158` (consentement, autre session).
- 2026-12-21 : `20261221163636` poussée par le `db:migrate` de la session annales-bac (avec `20261221163158` du
  consentement), sur décision de David ; lue dans `schema_migrations` ; 14 brouillons rangés avec leur point (7 sous
  « droite des milieux », 7 sous « triangles »). Relecture demandée.
- 2026-12-21 : relecture validée par David. Worktree `series-4e-milieux-fichier` ; générateur
  `questions/series-4e-milieux-fichier.py` : 14 séries, 82 items (77 questions et 5 cartes). Simulation prod :
  a6b11e5f et 6827dc2a refusés pour leur niveau (5e, emprunt écrit dans la composition validée) → `niveauxAcceptes:
['5']`. Essai local (modèle « Milieux 4e (essai) », chapitre de 6B West Bay, 14 neufs publiés en local, 6 empruntés
  absents ôtés de la copie) : 14 enregistrées, rattachées, publiées ; relance : rien d'écrit ; `pnpm voir --compte prof
--ordi` : Préparation dans sa section, deux parties dans l'ordre, rien en « Non classé », 0 erreur de console.
- 2026-12-21 : `publier-lot --publier` de David : 14/14 publiés (statut relu). Simulation : 14 séries prêtes, 0
  chapitre lié. `creer-series-chapitre --publier` de David : 14 enregistrées, 14 rattachées. Vérifié en prod (lecture
  seule) : 14 séries, 13 typées toutes avec notion et partie, 1 de Préparation dans sa section. Ids commités (PR
  #4415). Journal d'année : chapitre 11 fait, ligne « Préparations à revoir » ajoutée. La carte C1 (`76e0c4c9`,
  « Cours : la droite des milieux ») pourrait ouvrir la Préparation « Droite des milieux » de Thalès en 3e (5
  questions `bdcc75c5`, sans Cours) : proposé à David. Journal archivé.
