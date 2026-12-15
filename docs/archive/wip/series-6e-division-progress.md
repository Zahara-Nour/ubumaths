# Chantier `series-6e-division` — séries « Je vérifie que j'ai compris », la division (6e)

## Reprendre ici

_Mis à jour le 2026-12-13, après #4034 — chantier clos._

- **État** : clos. 13 modèles neufs publiés, erreurs prévues de 8 publiés, 13 séries écrites en prod et rattachées
  au modèle de chapitre ; journal d'année coché · **Prochaine action** : aucune (chapitre suivant :
  `/series-chapitre 6`) · **En attente de David** : rien · **Pièges en cours** : 0 chapitre de classe lié ·
  **Worktree / branche** : retirés.

---

## Chapitre (prod, lecture seule, 2026-12-13)

- Modèle de chapitre **« Faire des parts égales : la division »**, `b4817adc-7ae3-4f6c-b9e6-04fd00c67251`, grades
  `6`, `draft`. Chapitres de classe liés : **0**. Aucune série rattachée. Nom court du niveau : « 6e ».
- 4 points reliés : 6-121 (diviser un décimal par un entier < 10), 6-122 (problèmes de divisions décimales), 6-123
  (division euclidienne par un entier < 100), 6-124 (problèmes de divisions euclidiennes).
- Arbre : 6-123, 6-124 → « division euclidienne » (`52e22cd5`, Nombres et calculs › Entiers : division) ; 6-121,
  6-122 → « division » (`c1a01819`, Nombres et calculs › Décimaux : calculs).
- BO (`cycle-3/6-nombres.md`) : « division partition pour calculer la valeur d'une part et division quotition pour
  calculer le nombre de parts égales », mobilisés en résolution de problèmes, avec la division posée (euclidienne et
  décimale) dans des cas simples. Ni démonstration, ni algorithme, ni approfondissement.

## Inventaire (prod, publiés, 2026-12-13)

6 modèles de 6e publiés sur les 4 points, lus variation par variation (export dans le scratchpad) ; aucun brouillon.
**Aucun Cours** (sauf c04b78f8 v2, « que représente ce nombre ? », un « À savoir » à choix), **aucune Méthode**.

| Point | Modèles publiés (id8)                                                         |
| ----- | ----------------------------------------------------------------------------- |
| 6-121 | 7f0fbff0 (1 var., de tête), 26aceb03 (3 : décimal, quotient décimal, arrondi) |
| 6-122 | 87cfa41b (5 var.)                                                             |
| 6-123 | c04b78f8 (3 : égalité, égalité à corriger, vocabulaire), 3c9284c5 (3, posée)  |
| 6-124 | 3f4bacc6 (6 var.)                                                             |

Hors points du chapitre : de CM2, d6415687 et dfb52584 (division décimale **posée**, diviseur à un chiffre : les
seules dans le bloc « operation », cas du programme de 6e) ; de CM1-CM2 pour la Préparation : e55366fc, b3771f79,
4b666c28, 1f2d5097, 3437286f. Écartés : voir la fin de la composition.

**Erreurs prévues** (`question:specs --file` sur l'export, numéros de variation depuis 1) : 7f0fbff0 v1 ; 26aceb03
v1-3 ; 87cfa41b v1-3 ; 3f4bacc6 v1 (cases 1, 2), v2, v3 (cases 1, 2) ; Préparation : e55366fc v1-3, b3771f79 v1-3,
1f2d5097 v1-3, 3437286f v1-3. Leurs specs ont déjà des réponses fausses étiquetées (« Erreur : … ») : à reprendre
comme `expectedErrors`. c04b78f8, 3c9284c5, d6415687, dfb52584, 4b666c28 : rien à compléter.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-13)

Données : [`questions/series-6e-division-composition.py`](../../wip/questions/series-6e-division-composition.py) (séries,
modèles × quantité, variations retenues, à écrire, notes, écartés). Page à cocher par série :
https://claude.ai/artifact/TAnJCdmyDdU7R8EzE9YaA6 (capacité `db`).

| Partie                  | Groupes (rangement) · types                                                                                             | Séries | À écrire |
| ----------------------- | ----------------------------------------------------------------------------------------------------------------------- | ------ | -------- |
| 1. Division euclidienne | Division euclidienne C M A (5) · Problèmes de division euclidienne M P (6) · Bilan (10) — tous « division euclidienne » | 6      | 6        |
| 2. Division décimale    | Diviser un décimal par un entier C M A (7) · Problèmes de division décimale M P (5) · Bilan (12) — tous « division »    | 6      | 7        |
| Préparation             | La division au CM1 et au CM2 : e55366fc v2-3, b3771f79 v1, 4b666c28, 1f2d5097, 3437286f (numérotation depuis 1)         | 1      | 0        |

Ordre : euclidienne d'abord (entiers, reste), puis décimale (on continue après la virgule au lieu de garder le
reste). 12 séries + 1 de Préparation, **13 modèles à écrire** (`grades: ['6']`) : 2 cartes (division euclidienne,
diviser un décimal par un entier), 2 vrai/faux, 9 Méthodes (nombre de chiffres du quotient, vérifier une division
euclidienne, que répondre : quotient / quotient + 1 / reste, quelle division faire, continuer après la virgule,
étapes de 9,6 ÷ 4, vérifier par une multiplication, euclidienne ou décimale ?, division ou multiplication ?).

### Questions posées à David

1. Découpage et composition : oui ? Recommandation : oui.
2. d6415687 et dfb52584 (divisions décimales posées, CM2) dans la série Applications de 6e, `niveauxAcceptes:
["CM2"]` ? Recommandation : oui (aucune division décimale posée de 6e ; hors bilan).
3. Préparation « La division au CM1 et au CM2 », `niveauxPreparation: ["CM1", "CM2"]` ? Recommandation : oui.
4. Erreurs prévues des 8 modèles repris (4 du chapitre, 4 de la Préparation) : les compléter dans ce chantier, en
   phase 0 à part ? Recommandation : oui.

### Réponse de David (2026-12-13)

« je valide », en réponse au message qui reprenait la composition et les quatre recommandations : composition
validée ; **2. oui** (d6415687 et dfb52584 en Applications, `niveauxAcceptes: ["CM2"]`, hors bilan) ; **3. oui**
(Préparation, `niveauxPreparation: ["CM1", "CM2"]`) ; **4. oui** (erreurs prévues des 8 modèles repris dans ce
chantier, phase 0 à part).

## Lot des modèles : phase 0 (proposée le 2026-12-13)

13 modèles neufs, en brouillon, `grades: ['6']`, un point de 6e par modèle. Formes : **Cours** = 2 cartes
(`courseCard`, chacune un modèle à part, non évaluable) et 2 vrai/faux ; **Méthodes** = choix **simple** de la
démarche, sans calcul, ou étapes à ranger. Chaque variation a un coup de pouce. Aucune case à saisie : pas d'erreur
prévue à écrire, les pièges sont les propositions fausses. Titres distincts des modèles de la prod. Question
d'accès : personne ne lit rien de neuf (brouillons, visibles des seuls admin et prof). Rangement = nœud du point :
6-123, 6-124 → « division euclidienne » (`52e22cd5`) ; 6-121, 6-122 → « division » (`c1a01819`).

**A. Division euclidienne · Cours**

1. C1 Carte « La division euclidienne » : dividende, diviseur, quotient, reste ; 47 = (5 × 9) + 2 ; le reste est
   toujours plus petit que le diviseur ; reste nul → le diviseur divise le dividende. (6-123)
2. C2 Vrai ou faux, 3 var. : « dans 47 = (5 × 9) + 2, le reste est 9 » (faux) ; « 50 = (7 × 6) + 8 est l'égalité
   de la division euclidienne de 50 par 7 » (faux : 8 > 7) ; « si le reste est 0, le diviseur divise le dividende »
   (vrai), nombres tirés. ×2 (6-123)

**B. Division euclidienne · Méthodes**

1. M1 « Avant de poser 1 538 ÷ 7 : combien de chiffres aura le quotient ? » choix simple : 3, car 7 × 100 ≤ 1 538
   < 7 × 1 000 (pièges : 4, autant que le dividende ; 1 ; on ne peut pas savoir sans poser), nombres tirés (2 à 4
   chiffres au quotient). ×1 (6-123)
2. M2 « On trouve 158 = (7 × 22) + 4. Comment vérifier que c'est la division euclidienne de 158 par 7 ? » choix
   simple : calculer (7 × 22) + 4 et vérifier que 4 < 7 (pièges : calculer 7 × 22 seulement ; vérifier que
   22 + 4 = 26 ; vérifier que le reste est plus petit que le quotient), nombres tirés. ×1 (6-123)

**C. Problèmes de division euclidienne · Méthodes**

1. M3 « Que répondre ? » choix simple, 3 var. (158 œufs, boîtes de 12 : 158 = (12 × 13) + 2) : boîtes pleines → le
   quotient 13 ; boîtes pour tout ranger → 14, le quotient + 1 ; œufs qui restent → le reste 2 (pièges : les deux
   autres et 13,2), nombres tirés. ×2 (6-124)
2. M4 « Quelle division faut-il faire ? » choix simple, 2 var. : nombre de parts (158 élèves en équipes de 7 :
   combien d'équipes ?) et valeur d'une part (158 cartes distribuées à 7 joueurs : combien chacun ?) → la division
   euclidienne de 158 par 7 dans les deux cas (pièges : de 7 par 158 ; 158 × 7 ; 158 − 7), nombres tirés. ×1 (6-124)

**D. Diviser un décimal par un entier · Cours**

1. C3 Carte « Diviser un décimal par un entier » : on divise comme les entiers ; la virgule au quotient quand on
   abaisse le chiffre des dixièmes ; reste non nul : 7 = 7,0 = 7,00, on continue ; on vérifie par une
   multiplication ; certains quotients ne s'arrêtent jamais (10 ÷ 3 = 3,333…) : valeur arrondie ; exemple
   9,6 ÷ 4 = 2,4. (6-121)
2. C4 Vrai ou faux, 3 var. : « 7 ÷ 4 = 1,3 car 7 = (4 × 1) + 3 » (faux : 1,75) ; « pour continuer 7 ÷ 4, on peut
   écrire 7 sous la forme 7,00 » (vrai) ; « en continuant assez loin, 10 ÷ 3 finit par tomber juste » (faux),
   nombres tirés. ×2 (6-121)

**E. Diviser un décimal par un entier · Méthodes**

1. M5 « 7 ÷ 4 : quotient 1, reste 3. Que faire pour continuer ? » choix simple : écrire 7,0, placer la virgule au
   quotient et diviser 30 dixièmes par 4 (pièges : écrire 1,3 ; s'arrêter à 1 ; ajouter 3 au quotient), nombres
   tirés. ×1 (6-121)
2. M6 « Calculer 9,6 ÷ 4 » : 4 étapes à ranger (9 ÷ 4 = 2, reste 1 ; abaisser le 6 et placer la virgule au
   quotient ; 16 ÷ 4 = 4 ; vérifier : 4 × 2,4 = 9,6), nombres tirés. ×1 (6-121)
3. M7 « Pour vérifier que 15,6 ÷ 6 = 2,6, quel calcul faire ? » choix simple : 6 × 2,6 (pièges : 15,6 × 6 ;
   2,6 ÷ 6 ; 15,6 − 2,6), nombres tirés. ×1 (6-121)

**F. Problèmes de division décimale · Méthodes**

1. M8 « Division euclidienne ou division décimale ? » choix simple, 3 var. : 4 amis partagent 26 € (décimale :
   6,50 €) ; 26 élèves en équipes de 4, combien d'équipes complètes (euclidienne) ; un ruban de 26 m coupé en 4
   morceaux égaux (décimale), nombres tirés. ×2 (6-122)
2. M9 « Quel calcul donne la réponse ? » choix simple, 2 var. : 6 cahiers coûtent 10,20 €, prix d'un cahier →
   10,20 ÷ 6 ; un cahier coûte 1,70 €, prix de 6 cahiers → 1,70 × 6 (pièges : les autres opérations, 6 ÷ 10,20),
   nombres tirés. ×2 (6-122)

Bilans : chaque neuf évaluable (cartes exclues) y entre une fois : partie 1 → C2, M1, M2, M3, M4 ; partie 2 → C4,
M5, M6, M7, M8, M9.

## Erreurs prévues des modèles publiés : phase 0 (proposée le 2026-12-13)

8 modèles repris, **24 cases** sans erreur prévue (numéros de variation depuis 1). Chaque erreur a son message au
tutoiement et sa spec `incorrect` ; leurs specs actuelles « Erreur : … » deviennent des `expectedErrors` avec leur
message. Une erreur qui tombe sur la bonne réponse d'un tirage est ignorée par le juge. Deux seulement là où il n'y
en a pas trois de réelles. 3f4bacc6 v6 (jour de la semaine) reste sans erreur prévue : case à choix, les pièges sont
les autres jours. Ensuite : export, `update-published-questions.ts` en simulation, lancé par David.

**Division décimale de tête et posée** (7f0fbff0 v1 ; 26aceb03 v1-3 ; ex. 6,3 ÷ 9 ; 6,15 ÷ 3 ; 9 ÷ 4 ; 73 ÷ 6 ≈ ?) :
virgule oubliée (7 ; 205) ; un rang de trop ou de moins (0,07 ; 20,5) ; reste écrit après la virgule (9 ÷ 4 → 2,1) ;
quotient entier seulement (2) ; division arrêtée aux dixièmes (2,2) ; v3 : troncature (12,16), arrondi au dixième
(12,2), reste après la virgule (12,1).

**Problèmes de partage décimal** (87cfa41b v1-3 ; ex. 7,50 € entre 3 ; ruban de 4,2 m en 6 ; 4 stylos à 7,60 €) :
multiplié au lieu de divisé (22,5 ; 25,2) ; virgule oubliée (25 ; 7) ; un rang de trop (0,07) ; reste écrit après
la virgule (7,60 ÷ 4 → 1,15, spec existante).

**Problèmes de division euclidienne** (3f4bacc6 v1-3 ; ex. 103 œufs, boîtes de 12 ; 230 élèves, cars de 45 ;
66 jours) : boîte incomplète comptée (9) ; quotient et reste échangés ; œufs qui manquent au lieu de ceux qui restent
(12 − 7 = 5) ; cars : le + 1 oublié (5), le reste donné (5 → selon tirage) ; jours : semaines et jours échangés,
une semaine de trop.

**Préparation, CM1-CM2** (e55366fc v1-3, b3771f79 v1-3, 1f2d5097 v1-3, 3437286f v1-3) : les erreurs de leurs specs
actuelles, plus une ou deux par case : tout additionné (7 + 80) ou soustrait (560 − 7) au lieu de multiplier ou de
diviser, zéro oublié (56 ; 8) ; cartons : un de trop, le reste, le + 1 oublié, le quotient au lieu du reste ; ÷ 4 :
une seule moitié, zéro oublié, quotient tronqué, reste après la virgule ; moitié d'un décimal : parties séparées
(13,6 → 6,3), reste oublié (3,9 → 1,9), le double au lieu de la moitié.

### Réponse de David (2026-12-13)

« oui » : les deux phases 0 validées telles quelles (13 modèles neufs ; erreurs prévues des 8 repris).

## Lot des modèles : écriture (2026-12-13)

- Worktree `../ubumaths-wt-series-6e-division`, branche `feat/series-6e-division` (poussée). Générateur
  `docs/wip/questions/series-6e-division.py` → `scripts/questions/6e-series-division/` : **13** modèles,
  `grades: ['6']`, brouillons, rangement = nœud du point.
- Vérifié : `question:specs` 13/13 importables, specs vertes, sans avertissement ; simulation contre la prod : 13 à
  créer, 0 déjà en base ; créés en base locale (copie dans le scratchpad) ; aperçu admin (`pnpm voir --compte admin
--chrome`) de M3, M5, M6 : choix lisibles, virgules décimales, 0 erreur de console.
- Ordre affiché des étapes de M6 (`ranger-attendus.ts`) : `['3', '0', '1', '2']`.
- Corrigé en route : `\textcolor` hors `$` dans des corrections (C2, C4, M1 à M4) ; énoncé de M5 (« on trouve
  d'abord 37 = (8 × 4) + 5 »).

## Erreurs prévues des modèles publiés : écriture (2026-12-13)

- Générateur `docs/wip/questions/series-6e-division-erreurs.py`, instantané `scripts/questions/6e-series-division-publies/`
  → `scripts/questions/6e-series-division-erreurs/` (8 modèles, **56** erreurs prévues, une spec `incorrect` avec
  message par erreur), lot `division-erreurs-6` de `update-published-questions.ts` (fusionné avec
  `fonctions-erreurs-3` d'une autre session).
- Vérifié : `question:specs` 8/8 importables, sans avertissement ; seuls `expectedErrors` et `testSpecs` changent
  (contrôle par script) ; le générateur vérifie qu'aucune erreur ne tombe sur la bonne réponse de sa spec ;
  simulation : 8 cibles, les 56 specs neuves rouges sur la prod, vertes sur le fichier.

## Écritures en prod et rangement (2026-12-13)

- `create-questions --publier` lancé par David : 13 brouillons (0842eebd, 7048083d, 9d8abf2a, f94749ab, a077fd29,
  595b954a, 1f76360a, c98c7039, 37e0a7f4, 33ea5b73, 65422e1d, 62178135, 521c3ec8), ids écrits et commités ;
  vérifié en prod : brouillons, `grades ['6']`, sans nœud.
- `update-published-questions --lot division-erreurs-6 --publier` lancé par David : 8 modifiés ; vérifié en prod :
  toujours publiés, specs 16/17/18/31/5/28/14/19.
- `migration-rangement.ts` → `20261213203132_questions_6e_series_division_rangement_tags.sql` + fixture ; test
  `migrations-rangement-tags` vert avec, **rouge sans** (5 échecs ; fichier écarté puis remis depuis une copie,
  diff vide). Question d'accès : personne ne lit de contenu neuf (brouillons, aucune policy).
- Audit `security-auditor` : aucun finding bloquant. PR #4028 (conflit sur la liste des lots
  d'`update-published-questions.ts` résolu en gardant tous les lots, simulation du lot verte) mergée par `pr:merger`.
- La migration était déjà appliquée en prod (`db:migrate` d'une autre session) ; vérifié : les 13 brouillons sous
  leur nœud avec leur point (6-121 ×5, 6-122 ×2, 6-123 ×4, 6-124 ×2).
- Simulation `publier-lot.ts` : 13 brouillons passent le contrôle. Autre brouillon de 6e en prod, hors chantier :
  « Trouver la largeur d'un rectangle. ».

## Fichier des séries (2026-12-13)

- Relecture des 13 brouillons validée par David (« je valide »).
- `docs/wip/questions/series-6e-division-fichier.py` → `scripts/series/chapitres/6-division.json` : 12 séries
  typées + 1 de Préparation, 70 questions ; `niveauxAcceptes: ["CM2"]`, `niveauxPreparation: ["CM1", "CM2"]`.
- Simulation contre la prod : 24 refus, tous « pas publié (draft) » sur les 13 neufs ; rien d'autre.
- Essai local : modèle « Division 6e (essai) » `6d1d0000…0001` lié à un chapitre de la classe locale « NOELIE »
  (`…00d1`), Préparation du modèle insérée après le lien, celle par défaut ôtée ; 13 brouillons locaux publiés
  (SQL) ; 13 enregistrées, rattachées, publiées ; relance = 0 écriture ; `pnpm voir --compte prof` : Préparation en
  tête, deux parties, groupes, bilans en fin de partie, 0 erreur de console.
- Écrit en prod par David : 13 modèles publiés (`publier-lot`), puis 13 séries enregistrées et rattachées
  (0 chapitre lié, 0 publication) ; vérifié en prod : ordre, types, formes, parties, groupes, notions, section
  Préparation. #4034 mergée. Journal d'année coché (ch. 4 ✅ 13, ligne « Préparations à revoir ») ; aucune ligne
  « À revoir quand… » des niveaux suivants (3e, 2de) n'attendait ce chapitre ; deux pièges ajoutés au skill.
