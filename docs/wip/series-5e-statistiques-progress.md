# Chantier `series-5e-statistiques` — séries « Je vérifie que j'ai compris », Statistiques et probabilités (5e)

## Reprendre ici

_Mis à jour le 2026-12-21 : 24 modèles publiés, fichier des séries prêt._

- **État** : relecture validée, 24 modèles publiés par David (statut relu). Fichier des séries
  `scripts/series/chapitres/5-statistiques.json` (générateur `questions/series-5e-statistiques-fichier.py`) : 33 séries,
  167 items ; simulation prod : 33 prêtes, 0 refus, 0 chapitre lié ; essai local (« Statistiques 5e (essai) », classe
  6B West Bay) : 33 enregistrées, rattachées, publiées, relance sans écriture, page prof vue, 0 erreur de console ·
  **Prochaine action** : vérifier en prod, commiter le fichier avec ses ids, PR, merge, puis finir (archive, journal
  d'année, Préparations des niveaux suivants) · **En attente de David** : `update-published-questions --lot
statistiques-erreurs-5 --publier` et `creer-series-chapitre --publier` · **Pièges** : un `}}` LaTeX dans une branche
  de `{{if}}` la ferme trop tôt · **Worktree / branche** : `../ubumaths-wt-series-5e-statistiques-fichier`,
  `feat/series-5e-statistiques-fichier`.

---

Skill `series-chapitre`, niveau `5`, chapitre 12 du [journal d'année](cinquieme-progress.md).

## Chapitre (prod, lecture seule, 2026-12-21)

- Modèle de chapitre **« Résumer des données et prévoir le hasard : statistiques et probabilités »**,
  `033b3463-da20-4af4-ae33-d30e08a0f462`, grades `5`, six sections dont « Préparation » (`bde86226`). Chapitres de
  classe liés : **0**. Aucune série rattachée.
- 21 points reliés. Arbre (`curriculum_points.node_id`) : sous « Statistiques › Représenter des données »
  (`d5f49f81`) : 5-075 sur la notion ; 5-076, 5-134 → « effectifs et fréquences » (`e1dc7fcc`) ; 5-109, 5-136, 5-078 →
  « tableaux » (`5b23f7ba`) ; 5-110, 5-137, 5-112 → « diagrammes en barres » (`47f43989`) ; 5-111, 5-138, 5-113 →
  « diagrammes circulaires » (`c128fb52`) ; 5-077, 5-135, 5-114 → « courbes et repères » (`01588967`) ; 5-079 →
  « choisir une représentation » (`ef6c2622`). Sous « Statistiques › Indicateurs » : 5-080, 5-139 → « moyenne »
  (`7855ef87`). Sous « Probabilités › Expériences aléatoires » (`ef42f135`) : 5-082 → « événements » (`bf76cfc3`) ;
  5-083 → « équiprobabilité » (`52f15108`) ; 5-084 → « fréquences » (`fee494e2`).
- BO : ni démonstration ni algorithme (le tableur-grapheur n'est pas un programme) ; prolongement culturel
  (diagrammes de Florence Nightingale) ; automatismes de probabilités (échelle de 0 à 1, formes d'une probabilité,
  « une chance sur quatre »).

## Inventaire (prod, publiés, 2026-12-21)

Export dans le scratchpad, lu variation par variation.

| Groupe visé                | 5e (publiés)                                           | Autres niveaux utiles                                               |
| -------------------------- | ------------------------------------------------------ | ------------------------------------------------------------------- |
| Effectifs et fréquences    | 273050b8 (2), 21ebfb57 (5), d85ade81 (2, 5-078)        | —                                                                   |
| Moyenne                    | c73289f0 (2), 087c7c9c (2), 8190200a (3, choix)        | 4e : moyenne pondérée, hors 5e                                      |
| Lire une donnée            | c5aa0dd9 (2), eeba38c7 (2), 593cb70b (3), 06c07f43 (2) | 8435e844 (carte), bc331c81 (V/F), df574c92 (méthode) : CM2, 6       |
| Interpréter des données    | 446c1b41 (3), 98db0948 (6), 86e43598 (4), 927b676b (2) | —                                                                   |
| Représenter des données    | 79b46762 (2), 324e90e2 (2) (gestes de construction)    | 9852d62c (angle d'un secteur, 1re spé : écarté)                     |
| Choisir une représentation | ccb8407b (5, choix)                                    | —                                                                   |
| Expérience, issue, évène.  | 0d7dca16 (4)                                           | 4d716358 (4e)                                                       |
| Calculer une probabilité   | 5d0dc0e5 (3), f4f0d076 (2)                             | 6e : 218e78e9, dc2b10dc (méthodes), 78dcb478 (échelle), cartes, V/F |
| Répéter une expérience     | —                                                      | 6e : 06af6d1b (V/F), 818ef381 (méthode), eab9c477 (problème)        |

**Aucun Cours ni Méthode de 5e.** **Points sans modèle** : 5-075 (recueillir), 5-084 (répéter une expérience) ;
5-113 (diagramme circulaire) n'a qu'un modèle de 1re. **11 publiés de 5e retenus sans erreur prévue** sur des cases à
saisie (liste `SANS_ERREUR` de la composition). Tous les publiés de 5e ont un point.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-21)

Données : [`questions/series-5e-statistiques-composition.py`](questions/series-5e-statistiques-composition.py)
(totaux par script). Page à cocher : https://claude.ai/artifact/RvjPRGjMoPtWLH6evUqCHh.

| Partie                              | Groupes (rangement) · types                                                                                                                                                                           | Séries |
| ----------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ |
| 1. Effectifs, fréquences et moyenne | Effectifs et fréquences C M A P (« effectifs et fréquences ») · Moyenne C M A P (« moyenne ») · Bilan (13, « Statistiques »)                                                                          | 9      |
| 2. Lire et représenter des données  | Lire une donnée C M A · Interpréter des données C M A · Représenter des données C M A (les trois : « Représenter des données ») · Choisir une représentation C A (« choisir… ») · Bilan (18)          | 12     |
| 3. Probabilités                     | Expérience, issue, évènement C A (« événements ») · Calculer une probabilité C M A P (« équiprobabilité ») · Répéter une expérience C M A P (« fréquences ») · Bilan (13, « Expériences aléatoires ») | 11     |
| Préparation                         | « Lire des données et calculer une probabilité en 6e » : c382e240 v0, 9d601156 v0, d8a1484c v0, 4e196673, c1da3261 (carte), 101cd4bd v0 v2, 4290259a v1                                               | 1      |

32 séries typées + 1 de Préparation, **150 questions + 9 cartes** dans le bloc (compte du script) ; Préparation
8 items. **24 modèles à écrire** (`grades: ['5']`) : 8 cartes, 6 vrai/faux, 4 Méthodes, 2 Applications (angle d'un
secteur, 5-113 ; tableau d'effectifs et de fréquences, 5-084), 3 Problèmes (comparer deux groupes, dépouiller une
enquête 5-075, raisonner avec une moyenne) et 1 Problème de probabilités (comparer deux sacs). Chaque série porte le
nom de son groupe.

### Questions posées à David

1. Découpage et composition : oui ? Recommandation : oui.
2. `niveauxPreparation: ["6", "CM2"]`, et `niveauxAcceptes: ["6", "CM2"]` pour les modèles de 6e repris dans le bloc
   (cartes et méthode de lecture 8435e844, bc331c81, df574c92 ; méthodes et problèmes de probabilités 218e78e9,
   dc2b10dc, 78dcb478 v2 v3, 06af6d1b, 818ef381, eab9c477), plutôt que de les réécrire en 5e ? Recommandation : oui.
3. Erreurs prévues des 11 publiés de 5e repris, dans le lot de ce chapitre ? Recommandation : oui.
4. Le prolongement « diagrammes de Florence Nightingale » : laissé de côté (pas de série « Pour aller plus loin ») ?
   Recommandation : oui.

### Réponse de David (2026-12-21)

« oui », en réponse au message qui donnait une recommandation pour chacune des quatre questions : composition validée ;
**2. oui** (`niveauxPreparation: ["6", "CM2"]`, `niveauxAcceptes: ["6", "CM2"]`) ; **3. oui** (erreurs prévues des 11
publiés de 5e dans ce lot) ; **4. oui** (Florence Nightingale laissée de côté, pas de série « Pour aller plus loin »).

## Lot des modèles : phase 0 (proposée le 2026-12-21)

24 modèles neufs, en brouillon, `grades: ['5']`, un point de 5e par modèle, rangés sur le nœud de leur point (lu en
prod, 2026-12-21) : « effectifs et fréquences » `e1dc7fcc` (5-134) ; « Représenter des données » `d5f49f81` (5-075,
point sur la notion) ; « moyenne » `7855ef87` (5-080, 5-139) ; « tableaux » `5b23f7ba` (5-136) ; « diagrammes en
barres » `47f43989` (5-112, 5-137) ; « diagrammes circulaires » `c128fb52` (5-113) ; « courbes et repères » `01588967`
(5-135) ; « choisir une représentation » `ef6c2622` (5-079) ; « événements » `bf76cfc3` (5-082) ; « équiprobabilité »
`52f15108` (5-083) ; « fréquences » `fee494e2` (5-084). **Titres grepés en prod le 2026-12-21 (tous statuts) : aucun
pris** ; voisins évités : « Vrai ou faux : fréquence et probabilité » (6e), « Problème : quel sac choisir ? » (6e),
« Angle d'un secteur d'un diagramme circulaire » (1re), « Méthode : quelle fréquence pour comparer deux groupes ? »
(1re G). Question d'accès : personne ne lit rien de neuf (brouillons, visibles des seuls admin et prof).

Formes : **Cours** = 8 cartes (`courseCard`, chacune un modèle à part, non évaluable) et 6 vrai/faux,
`intent: "course"` ; **Méthodes** = choix **simple**, sans calcul, `intent: "method"` ; Applications et Problèmes à
saisie (P1 et P4 finissent par un choix). Chaque variation a un coup de pouce et une correction en étapes (sans « 1. »
en tête). Énoncés selon [enonces-redaction.md](../pratiques/enonces-redaction.md) : phrases à trou ; consigne commune
en `exerciseInstruction` seulement quand l'énoncé n'est que la formule ; `$$…$$` seulement seule ou en fin de phrase.
Tableaux de plus de 4 colonnes vérifiés sur petit téléphone (`pnpm voir --petit`). Pourcentages et angles tirés
entiers ; fractions attendues avec `acceptDecimal` quand le décimal est court. Variables : jamais `e` ni `i`. Erreurs
prévues : trois par case à écrire, vérifiées par script sur tous les tirages (aucune n'égale la bonne réponse ni une
autre erreur de la case ; sinon garde `{{if}}` vers une autre vraie erreur) ; les choix et vrai/faux n'en reçoivent
pas, le piège de chaque option va dans la correction.

| Id  | Titre                                                   | Point | Variations (détail : composition)                                     |
| --- | ------------------------------------------------------- | ----- | --------------------------------------------------------------------- |
| C1  | Carte : effectif et fréquence                           | 5-134 | carte                                                                 |
| C2  | Cours : vrai ou faux sur les fréquences                 | 5-134 | 4 : fréquence 1,5 ; 1/4 = 0,25 = 25 % ; somme 1 ; effectifs comparés  |
| M1  | Méthode : calculer une fréquence                        | 5-134 | 3 : quoi diviser ; passer au pourcentage ; comparer deux classes      |
| P1  | Problème : comparer deux groupes avec les fréquences    | 5-134 | 2 : sport en club (deux classes) ; demi-pensionnaires (deux collèges) |
| P2  | Problème : dépouiller une enquête                       | 5-075 | 2 : couleur préférée ; fruit préféré (20 réponses brutes)             |
| C3  | Carte : la moyenne d'une série                          | 5-080 | carte                                                                 |
| C4  | Cours : vrai ou faux sur la moyenne                     | 5-139 | 3 : valeur du milieu ; plus grande que le max ; + 1 à chaque note     |
| M2  | Méthode : calculer une moyenne                          | 5-080 | 2 : la démarche ; une note au-dessus de la moyenne                    |
| P3  | Problème : raisonner avec une moyenne                   | 5-080 | 3 : note manquante ; total d'une équipe ; deux groupes de même taille |
| C5  | Carte : interpréter des données                         | 5-137 | carte                                                                 |
| C6  | Cours : vrai ou faux sur l'interprétation des données   | 5-136 | 3 : âge le plus fréquent ; plus grand secteur ; plus forte hausse     |
| M3  | Méthode : interpréter un graphique ou un diagramme      | 5-135 | 3 : plus forte hausse ; âge le plus fréquent ; part d'un secteur      |
| C7  | Carte : représenter des données                         | 5-112 | carte                                                                 |
| C8  | Cours : vrai ou faux sur les diagrammes                 | 5-113 | 3 : 25 % → 25° ; axe à 50 ; 360° en tout                              |
| M4  | Méthode : construire un diagramme                       | 5-113 | 2 : angle d'un secteur ; échelle de l'axe                             |
| A1  | Calculer l'angle d'un secteur                           | 5-113 | 3 : effectif sur 36, 60 ou 72 ; pourcentage donné ; angle restant     |
| C9  | Carte : choisir une représentation                      | 5-079 | carte                                                                 |
| C10 | Carte : le vocabulaire du hasard                        | 5-082 | carte                                                                 |
| C11 | Cours : vrai ou faux sur expérience, issue et évènement | 5-082 | 4 : mesurer sa table ; obtenir 7 ; obtenir 5 ; nombre pair            |
| C12 | Carte : calculer une probabilité                        | 5-083 | carte                                                                 |
| C13 | Cours : vrai ou faux sur les probabilités               | 5-083 | 4 : une chance sur quatre ; loto ; dix fois 1 ; deux couleurs         |
| P4  | Problème : comparer deux probabilités                   | 5-083 | 2 : deux sacs (3/8, 5/12) ; roue contre dé                            |
| C14 | Carte : répéter une expérience                          | 5-084 | carte                                                                 |
| A2  | Remplir un tableau d'effectifs et de fréquences         | 5-084 | 3 : effectif de la 6e face ; fréquence en décimal ; pile en %         |

**Erreurs prévues des modèles neufs** (cases à écrire) :

| Modèle | Case                                   | Erreurs prévues                                                                                   |
| ------ | -------------------------------------- | ------------------------------------------------------------------------------------------------- |
| P1     | pourcentage de chaque groupe (×2)      | l'effectif pris pour un pourcentage ; la fréquence décimale sans × 100 ; la part des autres       |
| P2     | effectif d'une réponse                 | une réponse oubliée (− 1) ; une réponse comptée deux fois (+ 1) ; 20 − effectif (les autres)      |
| P2     | sa fréquence en pourcentage            | l'effectif écrit en % ; la fréquence décimale sans × 100 ; la part des autres                     |
| P3     | note manquante (4m − s)                | la moyenne des trois notes ; la moyenne visée m ; le total visé 4m sans soustraire                |
| P3     | total d'une équipe (m × n)             | m + n ; m ; m × (n − 1)                                                                           |
| P3     | moyenne de deux groupes de même taille | m₁ + m₂ ; le total des deux groupes ; l'écart m₂ − m₁                                             |
| A1     | angle depuis un effectif               | le pourcentage pris pour l'angle ; l'effectif ; l'angle sur 180°                                  |
| A1     | angle depuis un pourcentage            | le pourcentage ; l'angle sur 180° (1,8 p) ; l'angle du reste                                      |
| A1     | angle restant                          | 180° − somme ; la somme des autres ; 360° moins un angle oublié                                   |
| A2     | effectif de la 6e face                 | la somme des cinq ; le nombre de lancers ; le nombre de lancers ÷ 6 (gardé s'il n'est pas entier) |
| A2     | fréquence en décimal                   | l'effectif ; le pourcentage ; l'effectif ÷ 100                                                    |
| A2     | pile en pourcentage                    | l'effectif ; la fréquence décimale ; le pourcentage de face                                       |
| P4     | probabilité de chaque situation (×2)   | favorables ÷ défavorables ; fraction renversée ; la probabilité de l'autre couleur                |

Écarts à la composition, voulus : P2 « effectif ÷ nombre de catégories » et A2 « effectif ÷ 6 », « essais ÷ effectif »
remplacés (ils ne donnent pas un nombre qu'un élève écrit) ; P3 v2 précisée (deux groupes de même taille).

**Erreurs prévues des 11 publiés de 5e** (`export-question-templates.ts`, puis `update-published-questions.ts` lancé par
David ; contrôle par script : seuls `expectedErrors` et les specs ajoutées changent) :

| Modèle                            | Var.    | Erreurs prévues                                                                                          |
| --------------------------------- | ------- | -------------------------------------------------------------------------------------------------------- |
| `273050b8` compter des effectifs  | v0, v1  | n − 1 (une donnée oubliée) ; n + 1 (comptée deux fois) ; l'effectif total (20, 18)                       |
| `d85ade81` ranger dans un tableau | v0, v1  | chaque case : n − 1 ; n + 1 ; l'effectif total (16, 15)                                                  |
| `21ebfb57` calculer une fréquence | v1      | l'effectif ; le pourcentage ; l'effectif ÷ 100                                                           |
| `c5aa0dd9` lire un tableau        | v0 · v1 | effectif de la colonne voisine, l'âge, le total · l'âge voisin, le rang de la colonne, l'effectif lu     |
| `eeba38c7` lire un diagramme      | v0, v1  | la valeur lue graduation par graduation (÷ 2, ÷ 5) ; la graduation voisine (± 2, ± 5) ; la barre voisine |
| `593cb70b` lire un circulaire     | v0, v1  | part ÷ autres ; fraction renversée ; sur le nombre de catégories (3 ou 4)                                |
| `06c07f43` lire un graphique      | v0 · v1 | valeur de l'année voisine (± 1), l'année · l'année voisine (± 1), le rang de l'année, la valeur          |
| `446c1b41` interpréter un tableau | v1 · v2 | 12 ans compté, 13 ans seul, moins de 12 ans · les âges additionnés (50), 4 (colonnes), trois colonnes    |
| `0d7dca16` issues                 | v1      | 1 ; n − 1 ; n + 1                                                                                        |
| `5d0dc0e5` issues équiprobables   | v0–v2   | favorables ÷ défavorables ; fraction renversée ; la probabilité du contraire (v1 : 1/3, trois couleurs)  |
| `f4f0d076` décimal ou pourcentage | v0 · v1 | le pourcentage, l'effectif, l'effectif ÷ 100 · la fréquence décimale, le nombre de secteurs, perdre en % |

Les modèles empruntés à la 6e ont déjà leurs erreurs prévues sur les cases à écrire, ou n'ont que des choix.

### Question posée à David

Phase 0 du lot : oui ? Recommandation : oui.

**Réponse de David (2026-12-21)** : « oui ». Phase 0 du lot validée.

## Lot écrit (2026-12-21)

- Worktree `../ubumaths-wt-series-5e-statistiques`, branche `feat/series-5e-statistiques`.
- Générateurs `questions/series-5e-statistiques-p1.py`, `-p2.py`, `-p3.py` (trois agents `pedagogy-expert`, relus) :
  24 modèles dans `scripts/questions/5e-series-statistiques/`, **24/24 `question:specs` en code 0**, sans
  avertissement ; tirages des saisies vérifiés (30 212 + 746 + 6 505 : aucune erreur sur la bonne réponse, aucune
  paire d'erreurs d'une case égale) ; 400 tirages par modèle résolus par le moteur : aucun `{{…}}` restant.
- Erreurs des publiés : `questions/series-5e-statistiques-erreurs.py`, instantané `5e-series-statistiques-publies/`,
  sortie `5e-series-statistiques-erreurs/`, lot `statistiques-erreurs-5` d'`update-published-questions.ts`. 352 404
  tirages vérifiés, chaque branche de garde essayée par une spec (copie du scratchpad) ; **11/11 en code 0**, sans
  avertissement ; contrôle par script : seuls `expectedErrors` (cases qui n'en avaient pas) et des specs ajoutées
  changent. Simulation contre la prod : 11 à modifier.
- Simulation `create-questions` contre la prod : 24 à créer, 0 déjà en base. Essai local (copie dans le scratchpad) :
  24 brouillons ; aperçu admin sur petit téléphone (`pnpm voir --petit`) de P1 et A2 (tableau vertical) : 0 erreur de
  console.

### Écarts à la phase 0 (à valider)

1. **Nombres tirés** au lieu des valeurs fixes de la composition : P1 (classes de 20 et 25 élèves, collèges de 200 à
   500, parts différentes de 50 %) ; P3 (notes, équipes, groupes) ; P4 (sac A de 6 ou 8 boules, sac B de 10 ou 12 ;
   roue de 8, 10 ou 12 secteurs ; dé gagnant sur 1, 2, 4 ou 5 faces) ; A2 (40, 48, 50 ou 60 lancers ; 20, 25 ou 50 ;
   pile jamais 10 sur 20). 3/8 contre 5/12 reste un tirage de P4.
2. **P2** : les 20 réponses sont fixées par variation, la réponse demandée est tirée ; aucun effectif ne vaut 10.
3. **A1** : v0, « le pourcentage pris pour l'angle » seulement quand il est entier (13 tirages sur 78), sinon
   « l'effectif × 360 » ; « l'angle sur 180° » remplacé par « l'angle des autres secteurs » quand il n'est pas entier.
   v1 : pourcentages multiples de 5 ; à 50 %, « l'angle du reste » (= 180°) remplacé par « × 36 au lieu de × 3,6 ».
   v2 : trois angles connus de somme au plus 175°.
4. **A2** v0 : « lancers ÷ 6 » remplacé par « face 5 oubliée dans la somme » quand 6 ne divise pas le nombre de
   lancers.
5. **Méthodes** : M1 v2 a deux pièges de plus ; M1 v0, v2 et C2 v3 portent des nombres ; M3 et M4 v1 ont trois
   options, M4 v0 quatre.
6. **P4** : les deux saisies, puis le choix ; le décimal exact est accepté (0,375).
7. **M3** reste sous 5-135 (« courbes et repères ») comme validé, mais deux de ses trois variations portent sur un
   tableau et un diagramme circulaire.
8. **P1** ressemble au modèle de 5e « Problème : quelle classe a la plus grande proportion ? » (proportionnalité, même
   contexte du sport en club) ; titres différents. À voir à la relecture.
9. **Publiés** : `06c07f43` v0 a deux erreurs (l'année voisine, l'année), comme le tableau ; v1 prend l'année
   suivante. Replis des gardes hors tableau : n − 2 (`273050b8`), n + 2 (`d85ade81`), le nombre de parts
   (`593cb70b`), 1/n, 1/3, 2/8 (`5d0dc0e5`), 100/n (`f4f0d076`), deux graduations plus loin (`eeba38c7`), une autre
   colonne ou un autre âge (`c5aa0dd9`, `446c1b41`). Message commun à une erreur et à son repli là où la limite de 500
   caractères l'impose (`eeba38c7`, `06c07f43`).

Question à David : ces écarts, oui ? Recommandation : oui.

**Réponse de David (2026-12-21)** : « oui ». Écarts validés. PR #4394 mergée le même jour.
