# Chantier `series-6e-cercle` — séries « Je vérifie que j'ai compris », le cercle (6e)

## Reprendre ici

_Mis à jour le 2026-12-13, après #4019. Chantier clos._

- **État** : clos. 13 modèles neufs publiés, erreurs prévues de 4 modèles publiés, 16 séries en prod (`6-cercle.json`)
  · **Prochaine action** : aucune (chapitre suivant : `/series-chapitre 6`, ch. 4) · **En attente de David** : rien
  · **Pièges en cours** : 0 chapitre de classe lié (séries publiées nulle part tant qu'une classe n'est pas liée)
  · **Worktree / branche** : aucun.

---

## Chapitre (prod, lecture seule, 2026-12-13)

- Modèle de chapitre **« Tracer à distance égale : le cercle »**, `8f1859d2-1577-4b24-b6be-e87e2c4a160b`, grades
  `6`, `draft`. Chapitres de classe liés : **0**. Aucune série rattachée. Nom court du niveau : « 6e ».
- 5 points reliés : 6-160 (distance entre deux points), 6-161 (milieu), 6-162 (cercle, disque, rayon, diamètre,
  corde), 6-163 (cercle et disque, ensembles de points), 6-164 (problèmes de distances à un point).
- Arbre : les 5 points sont sous le même nœud, « Géométrie › Figures planes › cercle » (`2c566c85`) : toutes les
  séries ont cette notion, chaque groupe a un nom de groupe.
- BO (`cycle-3/6-espace.md`, « Distances » et « Cercles et disques ») : ni démonstration, ni algorithme, ni
  approfondissement.

## Inventaire (prod, publiés, 2026-12-13)

7 modèles de 6e publiés sur les 5 points, lus variation par variation (export dans le scratchpad) ; aucun brouillon.
**Aucun Cours** (sauf deux « À savoir » à choix : b8939937 v3 et v6, 48524505 v5), **aucune Méthode**.

| Point | Modèles publiés (id8)                                                         |
| ----- | ----------------------------------------------------------------------------- |
| 6-160 | 4a86db27 (4 var.)                                                             |
| 6-161 | 3ec74bbc (3 var.)                                                             |
| 6-162 | b8939937 (7 var.), 10d20825 (3, retrouver le programme), c9bc598a (3, tracer) |
| 6-163 | 48524505 (6 var.)                                                             |
| 6-164 | 2f3da9ce (6 var.)                                                             |

Hors points du chapitre : de CM1-CM2, 7d048525 (tracer un segment de longueur donnée), 2e15c33a (tracer un cercle de
rayon donné), f988f07a (cercle, disque, rayon, diamètre, corde, arc) pour la Préparation ; périmètre du disque
(ch. 10) et cercle circonscrit (ch. 12) écartés.

**Erreurs prévues** (`question:specs --file` sur l'export, numéros de variation depuis 1) : 5 cases sans erreur
prévue dans les modèles retenus : 4a86db27 v1 (AB = AC + CB), 3ec74bbc v1 (AI) et v2 (AB), b8939937 v2 (rayon ↔
diamètre), 2f3da9ce v3 (nombre de points à a de A et b de B). f988f07a v4 aussi, mais non retenue. Les autres cases
sont à choix ou à tracer (erreurs déjà prévues sur les tracés).

## Découpage et composition (validations 1 et 2, proposés le 2026-12-13)

Données : [`questions/series-6e-cercle-composition.py`](../../wip/questions/series-6e-cercle-composition.py) (séries,
modèles × quantité, variations retenues, à écrire, notes, écartés). Page à cocher par série :
https://claude.ai/artifact/R6NMzvCfUh2DJywNYdJRxm (capacité `db`).

| Partie              | Groupes (rangement `cercle`) · types                                                                                          | Séries | À écrire |
| ------------------- | ----------------------------------------------------------------------------------------------------------------------------- | ------ | -------- |
| 1. Distances        | Distance entre deux points C M A · Milieu d'un segment C M A · Bilan (9)                                                      | 7      | 7        |
| 2. Cercle et disque | Vocabulaire du cercle C M A · Cercle et disque : ensembles de points C A · Problèmes de distances à un point M P · Bilan (13) | 8      | 6        |
| Préparation         | Le cercle au CM2 : 7d048525, 2e15c33a, f988f07a v1 et v3 (numérotation depuis 1)                                              | 1      | 0        |

16 séries, **13 modèles à écrire** (`grades: ['6']`) : 4 cartes (distance, milieu, vocabulaire du cercle, cercle et
disque comme ensembles de points), 3 vrai/faux (distance, milieu, vocabulaire), 6 Méthodes (C sur [AB] ?, prouver un
milieu, placer un milieu, tracer le cercle de diamètre [AB], ouverture du compas pour un diamètre donné, que tracer
pour « à a de A et à b de B »). Pas de Méthodes pour « ensembles de points » : pas de démarche à choisir que la
série Applications ne fasse déjà.

### Questions posées à David

1. Découpage et composition : oui ? Recommandation : oui.
2. Préparation « Le cercle au CM2 », `niveauxPreparation: ["CM2"]` ? Recommandation : oui.
3. Erreurs prévues des 4 modèles repris (5 cases) : les compléter dans ce chantier, en phase 0 à part ?
   Recommandation : oui.

### Réponse de David (2026-12-13)

« je valide tes propositions » : composition validée ; **2. oui** (Préparation « Le cercle au CM2 »,
`niveauxPreparation: ["CM2"]`) ; **3. oui** (erreurs prévues des modèles repris dans ce chantier, phase 0 à part).

## Lot des modèles : phase 0 (proposée le 2026-12-13)

13 modèles neufs, en brouillon, `grades: ['6']`, un point de 6e par modèle, tous rangés sous le nœud « cercle ».
Formes : **Cours** = 4 cartes (`courseCard`, chacune un modèle à part, non évaluable) et 3 vrai/faux ; **Méthodes** =
choix **simple** de la démarche, sans calcul, ou étapes à ranger. Chaque variation a un coup de pouce. Aucune case à
saisie : pas d'erreur prévue à écrire, les pièges sont les propositions fausses. Titres distincts des modèles de la
prod. Question d'accès : personne ne lit rien de neuf (brouillons, visibles des seuls admin et prof).

**A. Distance entre deux points · Cours**

1. C1 Carte « La distance entre deux points » : AB est la longueur du segment [AB] ; AB est un nombre, [AB] un
   segment ; si C est sur [AB], AC + CB = AB ; sinon AC + CB est plus grand que AB (figure : deux chemins de A à B).
   (6-160)
2. C2 Vrai ou faux, 3 var. : « la notation [AB] désigne une longueur » (faux) ; « si AC + CB = AB, alors C est sur
   le segment [AB] » (vrai) ; « pour tout point C, AC + CB = AB » (faux). ×2 (6-160)

**B. Distance entre deux points · Méthodes**

1. M1 « On connaît AB, AC et CB. Comment savoir si C est sur le segment [AB] ? » choix simple : comparer AC + CB et
   AB (pièges : vérifier que AC = CB ; comparer AC et AB ; on ne peut pas savoir sans figure), longueurs tirées. ×1
   (6-160)

**C. Milieu d'un segment · Cours**

1. C3 Carte « Le milieu d'un segment » : I est sur [AB] et IA = IB ; alors IA = IB = AB ÷ 2 ; figure codée (deux
   longueurs égales). (6-161)
2. C4 Vrai ou faux, 3 var. : « si IA = IB, alors I est le milieu de [AB] » (faux : I peut être hors du segment) ;
   « le milieu d'un segment de 7 cm est à 3,5 cm de chaque bout » (vrai, longueur tirée) ; « si I est sur [AB],
   alors I est le milieu de [AB] » (faux). ×2 (6-161)

**D. Milieu d'un segment · Méthodes**

1. M2 « Pour prouver que I est le milieu de [AB], que faut-il vérifier ? » choix simple : I est sur [AB] et IA = IB
   (pièges : IA = IB seulement ; I est sur [AB] seulement ; IA = AB). ×1 (6-161)
2. M3 « Placer le milieu I d'un segment [AB] de 7,4 cm » : 3 étapes à ranger (mesurer AB : 7,4 cm ; calculer la
   moitié : 3,7 cm ; placer I sur [AB] à 3,7 cm de A), longueur tirée. ×1 (6-161)

**E. Vocabulaire du cercle · Cours**

1. C5 Carte « Cercle, centre, rayon, diamètre, corde, disque » : figure légendée ; « un rayon » est un segment,
   « le rayon » une longueur ; diamètre = 2 × rayon ; un diamètre est une corde qui passe par le centre ; le disque
   est le cercle et son intérieur. (6-162)
2. C6 Vrai ou faux, 3 var. : « un diamètre est une corde » (vrai) ; « une corde passe toujours par le centre »
   (faux) ; « le rayon est la moitié du diamètre » (vrai). ×2 (6-162)

**F. Vocabulaire du cercle · Méthodes**

1. M4 « Tracer le cercle de diamètre [AB] » : 3 étapes à ranger (placer le milieu I de [AB] ; piquer le compas en I
   et l'ouvrir jusqu'à A ; tracer le cercle). ×1 (6-162)
2. M5 « Pour tracer un cercle de diamètre 7 cm, de combien ouvrir le compas ? » choix simple : 3,5 cm, la moitié du
   diamètre (pièges : 7 cm ; 14 cm ; 7 cm, puis on trace la moitié du cercle), diamètre tiré. ×1 (6-162)

**G. Cercle et disque : ensembles de points · Cours**

1. C7 Carte « Cercle et disque : des ensembles de points » : le cercle de centre O et de rayon r est l'ensemble des
   points à r de O ; le disque, celui des points à r de O au plus ; M est sur le cercle si OM = r, dans le disque si
   OM ≤ r, hors du disque si OM > r (figure : trois points). (6-163)

**H. Problèmes de distances à un point · Méthodes**

1. M6 « Trouver les points situés à 3 cm de A et à 2 cm de B : que tracer ? » choix simple, 2 var. : « exactement »
   → le cercle de centre A de rayon 3 cm et celui de centre B de rayon 2 cm, puis leurs points communs (pièges : un
   seul cercle de centre A de rayon 5 cm ; le segment [AB] ; le milieu de [AB]) ; « au plus » → les deux disques et
   leur partie commune (pièges symétriques, cercles au lieu de disques), distances tirées. ×2 (6-164)

Bilans : chaque neuf évaluable (cartes exclues) y entre une fois : partie 1 → C2, M1, C4, M2, M3 ; partie 2 → C6,
M4, M5, M6.

## Erreurs prévues des modèles publiés : phase 0 (proposée le 2026-12-13)

4 modèles repris, **5 cases** sans erreur prévue (numéros de variation depuis 1). Chaque erreur a son message au
tutoiement et sa spec `incorrect` ; une erreur qui tombe sur la bonne réponse d'un tirage est ignorée par le juge.
Deux seulement là où il n'y en a pas trois de réelles. Ensuite : export, `update-published-questions.ts` en
simulation, lancé par David.

- **4a86db27 v1** (C sur [AB], AB = AC + CB ; ex. 3,4 et 2,8 → 6,2) : différence AC − CB (0,6) ; parties
  additionnées à part (5,12) ; retenue oubliée (5,2).
- **3ec74bbc v1** (AI d'après AB ; ex. AB = 5,6 → 2,8) : AB recopié (5,6) ; AB doublé (11,2).
- **3ec74bbc v2** (AB d'après AI ; ex. AI = 2,4 → 4,8) : AI recopié (2,4) ; AI divisé par 2 (1,2).
- **b8939937 v2** (rayon ↔ diamètre ; ex. r = 3,5 → 7 ; d = 7 → 3,5) : sens inversé (÷ 2 au lieu de × 2, et
  l'inverse) ; longueur recopiée.
- **2f3da9ce v3** (nombre de points à a de A et à b de B ; 0, 1 ou 2 selon a + b et AB) : « 2 » quand il y en a 0 ou
  1 (deux cercles se coupent toujours en deux points) ; « 1 » quand il y en a 2 (le seul point vu est sur [AB]) ;
  « 0 » quand il y en a 1 (cercles qui se touchent vus comme séparés). Messages selon le cas tiré.

### Question posée à David

Les deux phases 0 (13 modèles neufs ; erreurs prévues de 5 cases) : oui ? Recommandation : oui.

### Réponse de David (2026-12-13)

« oui » : les deux phases 0 validées telles quelles (13 modèles neufs ; erreurs prévues de 5 cases).

## Lot des modèles : écriture (2026-12-13)

- Worktree `../ubumaths-wt-series-6e-cercle`, branche `feat/series-6e-cercle` (poussée). Générateur
  `docs/wip/questions/series-6e-cercle.py` → `scripts/questions/6e-series-cercle/` : **13** modèles, `grades: ['6']`,
  brouillons, rangement « Géométrie > Figures planes > cercle ».
- Vérifié : `question:specs` 13/13 importables, specs vertes, sans avertissement ; simulation contre la prod : 13 à
  créer, 0 déjà en base ; créés en base locale (copie dans le scratchpad) ; aperçu admin (`pnpm voir --compte admin
--chrome --port 5177`) de C1, C5, C7 (figures), M3 (étapes, virgules) : 0 erreur de console.
- Ordre affiché des étapes de M3 et M4 (`ranger-attendus.ts`) : `['2', '0', '1']`.
- Corrigé en route : `\textcolor` hors `$` dans C7, M2, M3, M6.

## Erreurs prévues des modèles publiés : écriture (2026-12-13)

- Worktree `../ubumaths-wt-series-6e-cercle-erreurs`, branche `feat/series-6e-cercle-erreurs`, PR #4011 : générateur
  `docs/wip/questions/series-6e-cercle-erreurs.py`, instantané `scripts/questions/6e-series-cercle-publies/` →
  `scripts/questions/6e-series-cercle-erreurs/` (4 modèles, 5 cases, **12** erreurs prévues), lot `cercle-erreurs-6`.
- Vérifié : `question:specs` 4/4 importables, plus aucun « aucune erreur prévue » ; message cassé exprès → spec rouge ;
  simulation : 4 cibles, seuls `variations` et `testSpecs` changent.
- #4011 mergée par `pr:merger` (worktree des erreurs retiré).
- 4a86db27 : sans retenue, les erreurs « dixièmes comme un entier » et « retenue oubliée » rendent la bonne réponse
  (ignorées par le juge).

## Fichier des séries (2026-12-13)

- `scripts/series/chapitres/6-cercle.json` généré par `docs/wip/questions/series-6e-cercle-fichier.py` : 15 séries
  typées + 1 de Préparation, 75 questions ; 48524505 ×2 sur sa seule v4 (composition validée ; les deux tirages
  peuvent tomber sur le même cas, « au plus » ou « exactement »).
- Simulation contre la prod : 16 prêtes, 0 refus, 0 chapitre lié.
- Essai local : modèle « Le cercle 6e (essai) » `6dec3000…0001` lié à un chapitre de la classe locale « NOELIE »,
  13 brouillons locaux publiés (SQL), 10d20825 et c9bc598a ôtés de la copie (absents en local) ; 16 enregistrées,
  rattachées, publiées ; relance = 0 écriture ; `pnpm voir --compte prof` : Préparation en tête, deux parties,
  groupes, bilans en fin de partie, 0 erreur de console.
- Écrit en prod par David : 16 enregistrées, 16 rattachées ; vérifié en prod (ordre, types, parties, groupes,
  notions, formes, section Préparation). #4019 mergée.

## Journal

- 2026-12-13 : chapitre retrouvé, 5 points, 7 modèles exportés et lus ; composition et page publiées.
- 2026-12-13 : composition validée par David ; phases 0 du lot et des erreurs prévues proposées.
- 2026-12-13 : phases 0 validées ; lot écrit (13 modèles), specs vertes, essayé en base locale ; erreurs prévues écrites, PR #4011.
- 2026-12-13 : brouillons créés et erreurs prévues écrites en prod par David ; migration de rangement (test rouge sans, `security-auditor` sans finding bloquant), #4015 mergée.
- 2026-12-13 : migration appliquée en prod (déjà poussée par un `db push` d'une autre session) ; vérifié 13 nœuds, 13 tags.
- 2026-12-13 : 13 modèles publiés par David ; fichier des séries, simulation, essai local ; 16 séries écrites en prod par David et vérifiées ; #4019 mergée ; journal d'année coché ; chantier clos, journal archivé.
