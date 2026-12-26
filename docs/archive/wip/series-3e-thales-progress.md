# Chantier `series-3e-thales` — séries « Je vérifie que j'ai compris », Théorème de Thalès (3e)

## Reprendre ici

_Mis à jour le 2026-12-13 : chantier clos._

- **État** : clos. 15 modèles neufs publiés ; 12 séries (10 du bloc « Je vérifie que j'ai compris » + 2 de
  Préparation) enregistrées et rattachées au modèle de chapitre en prod (0 chapitre de classe lié aujourd'hui) ·
  **Prochaine action** : aucune · **En attente de David** : rien · **Pièges en cours** : aucun · **Worktree /
  branche** : aucun.

---

## Chapitre (prod, lecture seule, 2026-12-13)

- Modèle de chapitre **« Calculer une longueur inaccessible : le théorème de Thalès »**,
  `983853af-9be7-4f33-9a36-ed038654229c`, grades `3`, `draft`. Chapitres de classe liés : **0**. Aucune série.
- 4 points reliés : **3-022** (reconnaître la configuration), **3-059** (écrire l'égalité), **3-060** (calculer une
  longueur), tous trois sous la sous-notion « calcul de longueurs » (`63e3a973`) ; **3-055** (réciproque et
  contraposée), sous « réciproque » (`216be680`). Notion « Théorème de Thalès » (`cef797b1`), branche « Géométrie ».
- Automatisme du BO de 3e (Triangles) : « utiliser la droite des milieux » (point 4-033 de 4e). Prolongement :
  repères historiques seulement → pas de « Pour aller plus loin ».

## Inventaire (prod, publiés, 2026-12-13)

5 modèles de 3e : 3-022 → `16478dab` (6 var.) ; 3-059 → `034e6b74` (3) ; 3-060 → `f55d07b0` (9), `210bffdd` (3) ;
3-055 → `37c13d51` (4, toujours des points dans le bon ordre). Aucun modèle de cours, aucune Méthode, aucun
problème en contexte. Voisins lus variation par variation : `bdcc75c5` droite des milieux (4e), `44a3062b`
quatrième proportionnelle (4e), `21c79ea0` égalités de rapports (4e), `19889310` (3-037, ch. 7) ; 3e sans point
(ancien programme) : `277be356`, `a5e70b85` (homothétie), `1f133534` (triangles semblables), `1584c3b5`
(agrandissement). Aucun modèle de Thalès rangé ailleurs.

## Découpage et composition (validations 1 et 2, proposées le 2026-12-13)

Données : [`questions/series-3e-thales-composition.py`](../../wip/questions/series-3e-thales-composition.py).
Page unique : https://claude.ai/artifact/1TdcmddfioTCFADPHk8ajp (page de `page-a-cocher.ts` sur les 8 modèles
retenus, découpage et composition en tête).

| Partie                    | Groupe                   | Notion              | Types                                   |
| ------------------------- | ------------------------ | ------------------- | --------------------------------------- |
| Théorème de Thalès        | Configurations de Thalès | calcul de longueurs | Cours · Applications                    |
| Théorème de Thalès        | Calculer une longueur    | calcul de longueurs | Méthodes · Applications · Problèmes     |
| Théorème de Thalès        | —                        | calcul de longueurs | Bilan                                   |
| Réciproque et contraposée | —                        | réciproque          | Cours · Méthodes · Applications · Bilan |

10 séries du bloc, 61 questions ; **14 modèles à écrire** (`grades: ['3']`) : 2 cartes, 2 vrai/faux de Cours,
7 Méthodes, 1 Application (A1 : rapports égaux, points dans un ordre différent), 3 Problèmes en contexte (ombre et
pyramide, rivière, charpente). Préparation : « Droite des milieux » (5 q.), « Égalité de deux quotients » (4 q.),
modèles de 4e.

### Questions posées à David

1. Écarter les 4 modèles de 3e sans point (homothétie, triangles semblables, agrandissement) et `19889310`
   (3-037, ch. 7) ? Recommandation : oui.
2. Préparation : deux séries de 4e, `niveauxPreparation: ["4"]`, la droite des milieux en Préparation plutôt que
   dans les séries ? Recommandation : oui.
3. Couper `16478dab` par ses variations : 0 et 1 (nommer la configuration) en Cours, 2 à 5 en Applications et
   Bilan ? Recommandation : oui.

### Réponse de David (2026-12-13)

« Je valide », en réponse au message qui reprenait la page et les trois recommandations : **1. oui** (5 modèles
écartés) ; **2. oui** (Préparation, deux séries, `niveauxPreparation: ["4"]`) ; **3. oui** (`16478dab` coupé par
ses variations : 0 et 1 en Cours, 2 à 5 en Applications et Bilan).

## Lot des modèles : phase 0 (proposée le 2026-12-13)

14 modèles neufs, en brouillon, `grades: ['3']`, un point de 3e par modèle. Formes : **Cours** = vrai/faux et
2 cartes à retourner, chacune un modèle à part (`courseCard`, non évaluable) ; **Méthodes** = choix **simple** de
la démarche, sans calcul, ou étapes à ranger ; **A1** = choix ; **Problèmes** = case avec unité et figure (bloc
`figure`), erreurs prévues (rapport inversé, AB pris pour MB). Chaque variation a un coup de pouce. Titres
distincts des modèles de la prod. Question d'accès : personne ne lit rien de neuf (brouillons, visibles des seuls
admin et prof). Rangement = nœud du point : 3-022, 3-059, 3-060 → « calcul de longueurs » ; 3-055 → « réciproque ».

**A. Configurations de Thalès · Cours**

1. C1 Carte « Le théorème de Thalès » : (BM) et (CN) sécantes en A, (MN) // (BC) ⇒ AM/AB = AN/AC = MN/BC ;
   figures des triangles emboîtés et du papillon ; petit triangle au numérateur. — 3-022
2. C2 Vrai ou faux, 4 var. : sans droites parallèles (faux) ; AM/MB = AN/NC (faux) ; papillon, A entre M et B
   (vrai) ; MN/BC dans l'égalité (vrai). ×2 — 3-059

**B. Calculer une longueur · Méthodes** (3-060, sauf M4)

1. M1 « On connaît AM, AB, BC ; on cherche MN : quelle égalité ? » choix simple, 3 var. (MN, AN, AB cherchés). ×2
2. M2 « On connaît AM et MB, pas AB : par quoi commencer ? » choix simple, 2 var. (emboîtés : AB = AM + MB ;
   papillon : BM = AM + AB). ×1
3. M3 Calculer MN : 5 étapes à ranger (hypothèses ; égalité ; remplacer ; produit en croix ; conclure). ×1
4. M4 « Avant d'écrire l'égalité, que faut-il savoir ? » choix simple (parallèles et points alignés). ×1 — 3-022

**C. Calculer une longueur · Problèmes** (3-060), case, 2 var. chacun

1. P1 Hauteur par l'ombre : arbre et bâton ; pyramide de Khéops et bâton de Thalès. ×2
2. P2 Largeur d'une rivière (papillon). ×2
3. P3 Charpente ou toboggan : barre parallèle au sol, la longueur donnée est MB. ×2

**D. Réciproque et contraposée · Cours** (3-055)

1. C3 Carte « Réciproque et contraposée » : énoncés, ordre des points, à quoi sert chacune.
2. C4 Vrai ou faux, 4 var. (réciproque vraie ; contraposée vraie ; « sert à calculer une longueur » faux ; « l'ordre
   des points ne compte pas » faux). ×2

**E. Réciproque et contraposée · Méthodes** (3-055)

1. M5 « Quelle propriété ? » choix simple, 3 var. (parallèles → réciproque ; non parallèles → contraposée ;
   longueur → théorème ; option piège « Pythagore »). ×2
2. M6 Prouver (MN) // (BC) : 5 étapes à ranger. ×1
3. M7 « 3/7 et 4,5/10,5 : comment comparer ? » choix simple (produits en croix ; pièges : arrondir, comparer les
   numérateurs, comparer les différences). ×1

**F. Réciproque et contraposée · Application** (3-055)

1. A1 Rapports égaux, points dans un ordre différent : parallèles ? choix (non, la réciproque ne s'applique pas ;
   pièges : oui par la réciproque ; non par la contraposée) ; 2 var. (emboîtés, papillon). ×1

Bilans : chaque neuf évaluable (cartes exclues) y entre une fois : partie 1 → C2, M1, M2, M3, M4, P1, P2, P3 ;
partie 2 → C4, M5, M6, M7, A1.

## Journal

- 2026-12-13 : chapitre retrouvé, 4 points relevés, 12 modèles exportés et lus variation par variation (8 retenus) ;
  découpage et composition publiés sur une seule page.
- 2026-12-13 : découpage, composition et les 3 recommandations validés (« Je valide ») ; phase 0 du lot des 14
  modèles proposée.
- 2026-12-13 : phase 0 du lot validée (« Oui »).
- 2026-12-13 : lot écrit ([`questions/series-3e-thales.py`](../../wip/questions/series-3e-thales.py)) : **15** modèles (la
  phase 0 disait 14, sa liste en détaille 15 : C1–C4, M1–M7, A1, P1–P3). Écart à la phase 0 : C2 v1 « AM/MB = AN/NC
  (faux) » est en fait **vraie** quand (MN) // (BC) (triangles emboîtés) ; remplacée par « AM/MB = MN/BC » (faux, MB
  n'est pas un côté du grand triangle). Figures des Cours et Méthodes reprises de `16478dab` à coordonnées fixes ;
  figures des problèmes fixes, « pas à l'échelle » dit dans l'énoncé. Specs vertes (15 fichiers, 50 tirages par
  variation ; M2 corrigé : `\textcolor` hors `$`) ; simulation contre la prod : 15 à créer, 0 homonyme ; essai en
  base locale : 15 brouillons, aperçu admin de P1, P2, P3, A1, C1, C2 vu à 390 px (Chrome), 0 erreur de console ;
  mot « rivière » de la figure de P2 déplacé (il chevauchait [BC]).
- 2026-12-13 : #3953 mergée (lot des 15 modèles). Worktree de rangement ouvert sur `origin/main`
  (`data/series-3e-thales-rangement`). Création des brouillons en prod demandée à David.
- 2026-12-13 : 15 brouillons créés en prod par David (A1 `de54d03a` … P3 `3482fda5`, ids dans les fichiers).
  Migration de rangement générée (3-022, 3-059, 3-060 → « calcul de longueurs » ; 3-055 → « réciproque ») ;
  `migrations-rangement-tags.test.ts` vert avec (545 passés), rouge sans (5 échecs).
- 2026-12-13 : `security-auditor` : rien de bloquant (corps identique à la migration sœur des décimaux de 6e, additive,
  aucun accès élargi, `updated_at` préservé). Non bloquant : `migration list --linked` avant `db:migrate`.
- 2026-12-13 : #3958 mergée ; `migration list --linked` : seule `20261213090748` en attente ; `db:migrate` demandé à
  David.
- 2026-12-13 : `db:migrate` passé par David. Vérifié en prod : 15 brouillons rangés et tagués (2 + 1 + 6 « calcul de
  longueurs » / 3-022, 3-059, 3-060 ; 6 « réciproque » / 3-055). Relecture demandée.
- 2026-12-13 : relecture validée par David (« je valide »), aucun verdict en base. `publier-lot` en simulation : 15
  brouillons passent le contrôle ; `garde-niveaux-tags` : aucun niveau manquant. Publication demandée à David.
- 2026-12-13 : 15/15 publiés par David. Fichier des séries généré
  ([`questions/series-3e-thales-fichier.py`](../../wip/questions/series-3e-thales-fichier.py)) : 12 séries (10 du bloc + 2 de
  Préparation), 72 questions ; série « réciproque » sans groupe titrée « Réciproque et contraposée ». Simulation prod :
  12 prêtes, 0 refus. Essai local (modèle « Thalès 3e (essai) » lié au chapitre du même nom dans « 3e (essai) » ;
  section « Préparation » du modèle insérée, diffusée d'elle-même dans le chapitre ; 15 brouillons locaux publiés ;
  `210bffdd`, absent en local, retiré de la copie) : 12 enregistrées, rattachées, publiées ; relance = 0 écriture ; vu
  côté prof (ordinateur) : Préparation (2 séries), deux parties, groupes, bilans en fin de partie, 0 erreur de console.
- 2026-12-13 : #3975 mergée (fichier des 12 séries). Écriture en prod demandée à David.
- 2026-12-13 : écriture en prod par David : 12 enregistrées, 12 rattachées, 0 publication (0 chapitre lié). Vérifié
  en prod : 10 séries typées avec notion, partie et groupe, 2 de Préparation dans leur section. Chantier clos, journal
  archivé.
