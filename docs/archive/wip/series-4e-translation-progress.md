# Chantier `series-4e-translation` — séries « Je vérifie que j'ai compris », la translation (4e)

## Reprendre ici

_Mis à jour le 2026-12-19 : chapitre clos._

- **État** : chapitre clos ; 13 séries en prod (12 typées + 1 de Préparation), rattachées au modèle, fichier
  `scripts/series/chapitres/4-translation.json` · **Prochaine action** : aucune · **En attente de David** : rien ·
  **Pièges en cours** : aucun · **Worktree / branche** : aucun.

---

## Chapitre (prod, lecture seule, 2026-12-19)

- Modèle de chapitre **« Faire glisser une figure : la translation »**, `4d905b7d-ceaa-4317-a5b4-90860f5b98c9`, grades
  `4`, `draft`. Chapitres de classe liés : **0**. Aucune série.
- 4 points reliés : **4-030** (effet d'une translation), **4-031** (lien avec les parallélogrammes, les angles),
  **4-032** (conservations), tous sur le nœud « Géométrie › Translations » (`34971ab0`) ; **4-069** (modifier un
  programme donné ; « Algorithmique › Variables et instructions », `506c3771`).
- BO : ni démonstration ni approfondissement ; prolongement culturel (pavages d'Escher, de l'Alhambra) ; automatismes
  de la rubrique : symétrie axiale ou demi-tour, reconnaître un parallélogramme (5e).

## Inventaire (prod, publiés, 2026-12-19)

- 4e : `0150ef82` Effet d'une translation (4-030, 4 var.) ; `c8306505` Translation et parallélogramme (4-031, 3 var.,
  aussi 3e) ; `e7ef2835` Ce que conserve une translation (4-032, 5 var.) ; `d43fda5a` Modifier un programme avec
  condition (4-069, sans lien avec la translation). **Aucun Cours ni Méthode de 4e.**
- 3e (chapitre des vecteurs, partie Translation, `3-vecteurs.json`) : Cours `6dd778e0` (carte), `11b25659` (vrai/faux,
  4 var.) ; Méthode `a24bb462` (3 var.) ; `c30aba98` (repère) ; Problèmes `0b5e8250` (pavage), `ac665f1e` (courant).
  Aucun ne parle de vecteur.
- 5e (Préparation) : `0cbc5ab7`, `9920615f`, `95bea43b`, `b23f88b2`, `56bd9e26`, `aac77fdb`.
- `question:specs --template` sur les 15 : specs vertes ; un seul avertissement, `95bea43b` v0, variation non retenue.
  **Aucun publié à compléter.**

## Découpage et composition (validations 1 et 2, proposés le 2026-12-19)

Données : [`questions/series-4e-translation-composition.py`](../../wip/questions/series-4e-translation-composition.py).
Page unique : https://claude.ai/artifact/6JCFBMsVPvYHDAHNa1KEEo (découpage et composition en tête, puis les 15
modèles publiés retenus).

| Partie      | Groupe                          | Notion       | Types                                       |
| ----------- | ------------------------------- | ------------ | ------------------------------------------- |
| Translation | Effet d'une translation         | Translations | Cours · Méthodes · Applications · Problèmes |
| Translation | Translation et parallélogramme  | Translations | Cours · Méthodes · Applications             |
| Translation | Ce que conserve une translation | Translations | Cours · Méthodes · Applications             |
| Translation | Translater un tracé             | Translations | Algorithmes                                 |
| Translation | —                               | Translations | Bilan                                       |

13 séries (12 du bloc, 1 de Préparation), 67 questions et 5 cartes (`--total`). **9 modèles à écrire**
(`grades: ['4']`) : 2 cartes (C1, C3), 2 Cours vrai/faux (C2, C4), 2 Méthodes (M1, M2), 2 Applications à case
numérique (A1 angles, A2 cercle et polygone), 1 Algorithme tortue (T1). Bilan : 16 questions, sans T1.

### Questions posées à David

1. `niveauxAcceptes: ["3"]` : 6 modèles de 3e (`6dd778e0`, `11b25659`, `a24bb462`, `c30aba98`, `0b5e8250`,
   `ac665f1e`) dans les séries du bloc ? Recommandation : oui (aucun ne parle de vecteur ; les coordonnées relatives
   sont connues depuis la 5e).
2. Préparation de 5e (« Demi-tour, parallélogramme et angles de 5e », 2 cartes + 6 questions),
   `niveauxPreparation: ["5"]` ? Recommandation : oui.
3. Le lien translation–angles (4-031) dans le groupe « Ce que conserve une translation » (C3, A1) plutôt qu'un groupe
   à part ? Recommandation : oui (un groupe de 2 ou 3 questions seulement).
4. `d43fda5a` (Modifier un programme avec condition, 4-069) laissé hors de ce chapitre : il irait au chapitre 6
   (programmes de calcul) ? Recommandation : oui, le noter au journal d'année.

### Réponse de David (2026-12-19)

« Oui », en réponse au message qui reprenait la page et les quatre recommandations : découpage et composition
validés ; **1. oui** (`niveauxAcceptes: ["3"]`) ; **2. oui** (Préparation de 5e, `niveauxPreparation: ["5"]`) ;
**3. oui** (angles dans « Ce que conserve une translation ») ; **4. oui** (`d43fda5a` hors du chapitre, à noter au
journal d'année pour le chapitre 6).

## Lot des modèles : phase 0 (proposée le 2026-12-19)

9 modèles neufs, en brouillon, `grades: ['4']`, un point de 4e par modèle. Rangement : 4-030, 4-031, 4-032 →
« Translations » (`34971ab0`, nœud de ces points) ; 4-069 → « Variables et instructions » (`506c3771`, nœud du point ;
la série Algorithmes garde la notion « Translations » de son groupe). Titres distincts de la prod (vérifié). Question
d'accès : personne ne lit rien de neuf (brouillons, visibles des seuls admin et prof).

Formes : **Cours** = 2 cartes (`courseCard`, chacune un modèle à part) et 2 vrai/faux, `intent: "course"` ;
**Méthodes** = choix **simple**, sans calcul, `intent: "method"` ; **Algorithme** = bloc tortue, `intent: "algorithm"`.
Chaque variation a un coup de pouce et une correction (sans « 1. » en tête). Énoncés
([enonces-redaction.md](../../pratiques/enonces-redaction.md)) : vrai/faux en affirmation ; consignes communes en
`exerciseInstruction` ; `$$…$$` seulement en fin de phrase ; figures sur quadrillage, vues à 390 px.

Erreurs prévues : 3 par case sur A1 et A2 (cases numériques), vérifiées sur tous les tirages (aucune n'égale la
réponse, deux d'une même case ne coïncident pas). Cartes, vrai/faux, choix et tortue : pas d'erreur prévue (le
générateur la refuse sur un choix ; la tortue est jugée sur le tracé) ; le piège de chaque option va dans la
correction.

**A. Effet d'une translation · Cours** (4-030)

1. C1 « Carte : la translation, faire glisser une figure » : la translation qui transforme A en B fait glisser chaque
   point comme de A à B (même direction, même sens, même longueur) ; la figure glisse sans tourner ni se retourner ;
   figure : une figure, son image et les flèches parallèles ; différence avec la symétrie axiale (retourne) et le
   demi-tour (tête en bas) ; sur quadrillage : compter les carreaux de A à B.
2. C2 « Cours : effet d'une translation, vrai ou faux », 3 var. : une translation peut faire tourner une figure
   (faux) ; les flèches de chaque point vers son image ont même direction, même sens, même longueur (vrai) ; une
   figure et son image ont la même orientation (vrai). ×3

**B. Effet d'une translation · Méthodes** (4-030)

1. M1 « Méthode : reconnaître une translation », 3 var., figure F et G sur quadrillage pour les deux dernières :
   comment savoir si G est l'image de F par une translation (→ même déplacement pour chaque point, sans tourner ni se
   retourner ; pièges : même forme ; même aire ; G plus loin que F) ; G retournée comme dans un miroir (→ symétrie
   axiale ; pièges : translation, demi-tour, aucune) ; G tête en bas sans être retournée (→ demi-tour ; pièges :
   translation, symétrie axiale, aucune). ×3

**C. Ce que conserve une translation · Cours** (4-032)

1. C3 « Carte : ce que conserve une translation » : longueurs, angles, aires et périmètres, alignement, parallélisme,
   milieux ; image d'une droite = droite parallèle ; image d'un cercle = cercle de même rayon, de centre l'image du
   centre ; les angles : un angle qui glisse le long d'une sécante vient sur l'angle correspondant, de même mesure
   (figure : deux parallèles, une sécante).
2. C4 « Cours : ce que conserve une translation, vrai ou faux », 3 var. : l'image d'un cercle de rayon r cm est un
   cercle de rayon r cm (vrai, r tiré) ; l'image du milieu de [AB] est le milieu de [A'B'] (vrai) ; l'image d'un
   triangle peut avoir une aire plus grande (faux). ×3

**D. Ce que conserve une translation · Méthodes** (4-032)

1. M2 « Méthode : une longueur ou un angle par translation », 3 var., figure ABC → DEF : on connaît AB, on cherche DE
   (→ la translation conserve les longueurs, DE = AB ; pièges : mesurer sur la figure ; DE = AD, longueur du
   glissement ; on ne peut pas savoir) ; on connaît l'angle ABC, on cherche DEF (→ égal ; pièges : supplémentaire ;
   égal à BAC ; on ne peut pas savoir) ; quel segment est l'image de [BC] (→ [EF] ; pièges : [DE] ; [DF] ; [BE]). ×3

**E. Ce que conserve une translation · Applications**

1. A1 « Angle image par une translation » (4-031), case numérique en degrés, 2 var. : l'angle xAy est l'image de
   l'angle uOv par la translation qui transforme O en A, uOv mesure a° ; deux parallèles, l'une image de l'autre par
   une translation le long de la sécante, angle marqué a°, combien mesure l'angle correspondant ? a tiré de 35 à 80,
   ni 45 ni 60 ; erreurs prévues : 180 − a, 90 − a, 360 − a. ×2
2. A2 « Rayon, périmètre et aire de l'image par une translation » (4-032), case numérique, 3 var., la longueur du
   glissement d est donnée : rayon de l'image d'un cercle de rayon r (erreurs : 2r, r + d, d) ; périmètre de l'image
   d'un triangle de côtés a, b, c (erreurs : a + b, a + b + c + d, d) ; aire de l'image d'un rectangle L × l (erreurs :
   2(L + l), 2Ll, L + l) ; nombres tirés, distincts. ×3

**F. Translater un tracé · Algorithmes** (4-069)

1. T1 « Translater un tracé de la tortue », bloc ```tortue (`niveau: 4e`, `départ:` = le programme du tracé,
   `montrer: oui` = l'image en gris, `comparer: position`), 3 var. : un carré à faire tracer k carreaux plus à droite ;
   un rectangle k carreaux plus haut ; un L k carreaux à droite et m plus haut ; attendu : lever le stylo, le
   glissement, baisser le stylo, puis le tracé ; k, m tirés. ×3

Bilan : chaque neuf évaluable y entre une fois (C2, M1, C4, M2, A1, A2) ; T1 hors bilan.

## Journal

- 2026-12-19 : chapitre retrouvé (4 points, 0 classe liée), inventaire, découpage et composition proposés (page à
  cocher).
- 2026-12-19 : découpage et composition validés (« Oui », réponses 1 à 4 : oui) ; phase 0 du lot proposée.
- 2026-12-19 : phase 0 validée (« oui »). Lot écrit
  ([`questions/series-4e-translation.py`](../../wip/questions/series-4e-translation.py), dossier
  `scripts/questions/4e-series-translation/`) : 9 modèles, 66 specs vertes, aucun avertissement ; erreurs prévues de A1 et
  A2 sur les 1 275 tirages : aucune n'égale la réponse, aucune paire ne coïncide ; simulation contre la prod : 9 à créer,
  0 homonyme ; essai local (copie) : 9 brouillons, aperçu admin de C1, C3, M1, M2, A1, T1 à 390 px, 0 erreur de console.
  Écarts à la phase 0 : T1 sans `niveau: 4e` (blocs de base, lever et baisser le stylo y sont) ; variables du rectangle
  d'A2 `lo`, `la`.
- 2026-12-19 : #4284 mergée. Worktree de rangement ouvert, simulation rejouée (9 à créer). 9 brouillons créés par David
  (`create-questions --publier`), relus en prod (draft, grades 4). Migration
  `20261219102339_questions_4_series_translation_rangement_tags.sql` : test vert avec (883), 5 échecs sans.
  `security-auditor` : aucun finding bloquant (additive, 9 ids, aucun accès ouvert). PR #4286. Générateur du fichier
  des séries prêt ([`questions/series-4e-translation-fichier.py`](../../wip/questions/series-4e-translation-fichier.py)) : essayé
  sur les ids locaux, 13 séries, 72 items (67 questions + 5 cartes).
- 2026-12-19 : #4286 mergée ; `db:migrate` par David (seule la migration du rangement, simulée juste avant) ; rangement
  vérifié en prod (8 sous « Translations », T1 sous « Variables et instructions », un point chacun). Relecture demandée.
- 2026-12-19 : relecture : « je valide ». 9/9 publiés par David (`publier-lot --publier`, statut relu). Fichier des séries
  (`scripts/series/chapitres/4-translation.json`) : 13 séries, 72 items (67 questions + 5 cartes) ; essai local (modèle
  « Translation 4e (essai) », chapitre dans « 6B West Bay », 8 modèles pris par leur titre) : 13 enregistrées,
  rattachées, publiées, relance vide, page du prof vue (Préparation, 4 groupes, bilan en fin de bloc), 0 erreur de
  console. Simulation contre la prod : 13 prêtes, 0 refus. `--publier` par David : 13 enregistrées, 13 rattachées, 0
  chapitre lié. Vérifié en prod : 13 rattachements, 12 typées avec notion et partie, 1 en Préparation. Chapitre clos.
