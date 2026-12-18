# Chantier `series-5e-relatifs` — séries « Je vérifie que j'ai compris », Nombres relatifs (5e)

## Reprendre ici

_Mis à jour le 2026-12-18, chantier clos et archivé._

- **État** : clos. 8 publiés repris (44 erreurs prévues), 17 modèles neufs publiés, 16 séries écrites en prod et
  rattachées au modèle « Aller sous zéro : les nombres relatifs » ; fichier `scripts/series/chapitres/5-nombres-relatifs.json`
  (#4258) · **Prochaine action** : aucune ; chapitre suivant de 5e : `/series-chapitre 5` (symétrie centrale) ·
  **En attente de David** : rien · **Pièges en cours** : 0 chapitre de classe lié (les classes auront les séries en
  liant un chapitre au modèle) · **Worktree / branche** : aucun.

---

## Chapitre (prod, lecture seule, 2026-12-18)

- Modèle de chapitre **« Aller sous zéro : les nombres relatifs »**, `da401496-75f6-4e56-b337-05c589fa5bba`, grades
  `5`, `draft`, six sections dont « Préparation ». Chapitres de classe liés : **0**. Aucune série rattachée.
- 13 points reliés. Arbre (`curriculum_points.node_id`) : 5-012, 5-013, 5-120, 5-014 → « définition » (sous
  « Relatifs : sens et écritures ») ; 5-015 → « Relatifs : sens et écritures » (notion) ; 5-016, 5-121 → « droite
  graduée » ; 5-017, 5-122 → « ordre » ; 5-046, 5-127, 5-047, 5-128 → « coordonnées dans le plan » (Géométrie ›
  Repérage et déplacements).
- BO : ni démonstration, ni algorithme, ni approfondissement ; prolongement historique (Brahmagupta) seulement.
  Automatismes du repérage (décimaux sur une demi-droite graduée) → Préparation.

## Inventaire (prod, publiés, 2026-12-18)

15 modèles de 5e publiés sur les 13 points, tous lus variation par variation (export dans le scratchpad), aucun
brouillon. **Aucun Cours, aucune Méthode** (fc8fb430, choix positif/négatif, rangé en Cours). Rien de 4e ni de 6e
sur ces nœuds ; 6e et CM pour la Préparation.

| Point | Modèles publiés (id8)                   |
| ----- | --------------------------------------- |
| 5-012 | f7f22023 (0 − a), 756bdbb7 (−a = 0 − a) |
| 5-013 | 0f182533                                |
| 5-120 | 3b9d3ec2                                |
| 5-014 | fc8fb430                                |
| 5-015 | c52836ad                                |
| 5-016 | 2f1302fe                                |
| 5-121 | 64a067cf                                |
| 5-017 | e0b6d00a, 12e27dba                      |
| 5-122 | 8683328e                                |
| 5-046 | a5418354                                |
| 5-127 | e4d1ea01                                |
| 5-047 | d4f38d30                                |
| 5-128 | d4d56c1b                                |

**Erreurs prévues** (`question:specs --file` sur l'export, 15/15 code 0, specs vertes) : sans erreur prévue, parmi les
retenus : 0f182533 2f1302fe 3b9d3ec2 756bdbb7 a5418354 c52836ad d4f38d30 (v1, v2) f7f22023. Sans case à saisie :
choix (fc8fb430, e0b6d00a, 12e27dba), rangement (8683328e), points à placer (64a067cf, e4d1ea01, d4d56c1b).

## Découpage et composition (validations 1 et 2, proposés le 2026-12-18)

Données : [`questions/series-5e-relatifs-composition.py`](../../wip/questions/series-5e-relatifs-composition.py) (totaux par
script). Page à cocher : https://claude.ai/artifact/VCCJbaBRFnWRi2Ppwr74wC (capacité `db`).

| Partie                     | Groupes (rangement) · types                                                                                                                                                                        | Séries | À écrire |
| -------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ | -------- |
| 1. Les nombres relatifs    | Signe, opposé, distance à zéro (définition) C A · Des nombres sous zéro (Relatifs : sens et écritures) P · Droite graduée (droite graduée) C M A · Comparer et ranger (ordre) C M A P · Bilan (23) | 11     | 13       |
| 2. Se repérer dans le plan | Coordonnées d'un point (coordonnées dans le plan) C M A · Bilan (7)                                                                                                                                | 4      | 4        |
| Préparation                | Repérer et comparer des décimaux en 6e : 85bd1a70 ×2, ef73bd99, a1b46489 ×2 (v0, v2), 92db5823, 6dba93c8 (v1), 03c5df14 (v0), a434bd68 (CM1)                                                       | 1      | 0        |

15 séries typées + 1 de Préparation, **97 questions** dans le bloc (compte du script), plus 4 cartes ; **17 modèles à
écrire** (`grades: ['5']`) : 4 cartes (nombres relatifs, droite graduée, comparer, repère), 4 vrai/faux, 6 Méthodes
(graduation d'abord, entre quels entiers, étapes pour placer, comparer deux négatifs, sens de déplacement, étapes
pour lire des coordonnées), 1 Application (encadrer un relatif), 2 Problèmes (que veut dire ce nombre, comparer en
contexte). Écartés : d4f38d30 v5 (fractions irréductibles), 6dba93c8 hors v1.

### Questions posées à David

1. Découpage et composition : oui ? Recommandation : oui.
2. Préparation « Repérer et comparer des décimaux en 6e », `niveauxPreparation: ["6", "CM2", "CM1"]` ?
   Recommandation : oui.
3. Erreurs prévues des 8 modèles publiés repris qui n'en ont pas : dans ce chantier, phase 0 à part ?
   Recommandation : oui.

### Réponse de David (2026-12-18)

« je valide », en réponse au message qui reprenait la composition et les trois recommandations : composition
validée ; **2. oui** (`niveauxPreparation: ["6", "CM2", "CM1"]`) ; **3. oui** (erreurs prévues des 8 modèles repris
dans ce chantier, phase 0 à part).

## Lot des modèles : phase 0 (proposée le 2026-12-18)

17 modèles neufs, en brouillon, `grades: ['5']`, un point de 5e par modèle, rangement = nœud du point (vérifié :
chaque point est sur ce nœud ; 5-015 est sur la notion « Relatifs : sens et écritures »). Formes : **Cours** = 4
cartes (`courseCard`, chacune un modèle à part, non évaluable) et 4 vrai/faux ; **Méthodes** = choix **simple**,
sans calcul, ou étapes à ranger ; A1 à saisie ; P1 en choix, P2 en choix et rangement. Chaque variation a un coup de
pouce. Énoncés selon [enonces-redaction.md](../../pratiques/enonces-redaction.md) : phrase à trou, consigne commune en
`exerciseInstruction`, formules dans la ligne (`$$…$$` seulement seule ou en fin de phrase). Titres grepés en prod le
2026-12-18 : aucun pris. Seule case à saisie : A1 (erreurs prévues ci-dessous) ; les choix n'en reçoivent pas, le
piège de chaque option va dans la correction. Question d'accès : personne ne lit rien de neuf (brouillons, visibles
des seuls admin et prof).

**A. Signe, opposé, distance à zéro** (« définition »)

1. C1 « Cours : les nombres relatifs », carte : un nombre relatif a un signe et une distance à zéro ; positifs,
   négatifs, 0 est les deux ; « strictement » exclut 0 ; l'opposé de 3,5 est −3,5 ; la distance à zéro de −7 est 7.
   (5-012)
2. C2 « Cours : vrai ou faux sur l'opposé et la distance à zéro », 4 var. : « l'opposé de −a est a » (vrai) ; « 0 est
   strictement positif » (faux) ; « la distance à zéro de −a est −a » (faux) ; « un nombre et son opposé ont la même
   distance à zéro » (vrai), nombres tirés. (5-013)

**B. Des nombres sous zéro** (« Relatifs : sens et écritures »)

3. P1 « Problème : que veut dire ce nombre relatif ? », choix simple, 3 var. : plongeur à −a m (a m sous la surface ;
   pièges : a m au-dessus, à a m du fond, à a m de la plage) ; ascenseur à l'étage −a (a-ième sous-sol ; pièges :
   a-ième étage, a étages sous le dernier, rez-de-chaussée) ; thermomètre à −a °C (a degrés sous zéro ; pièges : a
   degrés au-dessus, il fait a degrés de moins qu'hier, il gèle à a degrés). (5-015)

**C. Droite graduée** (« droite graduée »)

4. C3 « Cours : la droite graduée et les nombres relatifs », carte : origine, unité, sens ; négatifs à gauche de 0 ;
   abscisse d'un point ; les points d'abscisses 3 et −3 sont à la même distance de l'origine ; −2,5 est entre −3 et
   −2. (5-016)
5. C4 « Cours : vrai ou faux sur la droite graduée et les relatifs », 4 var. : « −a est à droite de −b » (a < b,
   vrai) ; « le point d'abscisse −a,5 est entre −a et −(a+1) » (vrai) ; « −1,5 est plus près de 0 que −1 » (faux) ;
   « A(−a) et B(a) sont à la même distance de l'origine » (vrai), nombres tirés. (5-016)
6. M1 « Méthode : lire une abscisse, par quoi commencer », choix simple, 2 var. (droite en demis ; en quarts) :
   chercher ce que vaut une graduation entre 0 et 1 (pièges : compter les traits depuis le bord gauche ; lire le
   nombre écrit le plus proche ; compter vers la droite depuis 0). (5-016)
7. M2 « Méthode : entre quels entiers placer un relatif », choix simple, 3 var. (−a,b ; −0,b ; −a,5) : entre −(a+1) et
   −a (pièges : entre a et a+1 ; entre −a et −(a−1) ; entre −a et 0), nombres tirés. (5-121)
8. M3 « Méthode : les étapes pour placer un relatif », 3 étapes à ranger (repérer 0 ; aller jusqu'à −a vers la
   gauche ; avancer encore de b dixièmes vers la gauche), 2 var. (−a,b ; −0,b), nombres tirés. (5-121)

**D. Comparer et ranger** (« ordre »)

9. C5 « Cours : comparer deux nombres relatifs », carte : un négatif est plus petit qu'un positif ; de deux négatifs,
   le plus petit a la plus grande distance à zéro (le plus à gauche) ; −7 < −3 ; −2,5 < −2,15. (5-017)
10. C6 « Cours : vrai ou faux sur la comparaison des relatifs », 4 var. : « −a < −b » avec a > b (vrai) ; « −a,b >
    −a,c » avec b < c en chiffres trompeurs (faux) ; « −a < 0 < b » (vrai) ; « de deux négatifs, le plus grand a la
    plus grande distance à zéro » (faux), nombres tirés. (5-017)
11. M4 « Méthode : comparer deux nombres négatifs », choix simple, 2 var. (entiers ; −3,7 et −3,25) : comparer les
    distances à zéro, la plus grande donne le plus petit (pièges : le plus grand chiffre gagne ; le plus de chiffres
    gagne ; on ne peut pas comparer deux négatifs). (5-017)
12. A1 « Encadrer un relatif entre deux entiers consécutifs », consigne `Complète.`, deux cases ($? < -4{,}3 < ?$),
    2 var. : −a,b (a de 1 à 9) ; −0,b. Erreurs prévues : case de gauche → −a (bornes inversées), a (encadrement de
    l'opposé : 4 < 4,3 < 5) ; case de droite → −(a+1) (bornes inversées), a+1 (opposé). Pour −0,b : gauche → 0, 1 ;
    droite → −1, 1. Deux erreurs par case : une troisième ne serait pas une vraie erreur d'élève. (5-017)
13. P2 « Problème : comparer des relatifs en contexte », 3 var. : la ville la plus froide (choix, trois villes, une
    positive, deux négatives) ; le plongeur le plus profond (choix, altitudes négatives) ; ranger les températures de
    la semaine (rangement, du plus froid au plus chaud), nombres tirés distincts. (5-122)

**E. Coordonnées d'un point** (« coordonnées dans le plan »)

14. C7 « Cours : le repère du plan », carte : origine, axe des abscisses (horizontal), axe des ordonnées (vertical) ;
    A(3 ; −2) : l'abscisse d'abord ; un point de l'axe des abscisses a une ordonnée nulle, de l'axe des ordonnées une
    abscisse nulle. (5-047)
15. C8 « Cours : vrai ou faux sur le repère du plan », 4 var. : « A(a ; −b) est sous l'axe des abscisses » (vrai) ;
    « le point (0 ; b) est sur l'axe des abscisses » (faux) ; « dans A(a ; b), a se lit sur l'axe vertical » (faux) ;
    « (−a ; b) est à gauche de l'axe des ordonnées » (vrai), nombres tirés. (5-047)
16. M5 « Méthode : dans quel sens partir pour placer un point », choix simple, 2 var. (A(−a ; b), A(a ; −b)) : a unités
    vers la gauche le long de l'axe des abscisses, puis b vers le haut (pièges : a vers le bas ; b vers la gauche puis
    a vers le haut ; a vers la droite). (5-128)
17. M6 « Méthode : les étapes pour lire des coordonnées », 3 étapes à ranger (de A, aller verticalement jusqu'à l'axe
    des abscisses et lire l'abscisse ; de A, aller horizontalement jusqu'à l'axe des ordonnées et lire l'ordonnée ;
    écrire A(abscisse ; ordonnée)), 1 var. (5-047)

## Erreurs prévues des modèles publiés : phase 0 (proposée le 2026-12-18)

8 modèles repris, toutes les cases sans erreur prévue (d4f38d30 : v1 et v2 seulement, les autres en ont). Message au
tutoiement et spec `incorrect` par erreur ; parcourues par script sur tous les tirages : aucune ne tombe sur la bonne
réponse ni sur une autre erreur de la case (sinon garde `{{if}}`). Ensuite : export, `update-published-questions.ts`
en simulation, lancé par David. Moins de trois erreurs quand une troisième ne serait pas une vraie erreur d'élève (dit
pour chaque modèle).

- **0f182533** opposé (v0 : de a ; v1 : de −a) : signe gardé (a ; −a) ; 0 ; l'inverse confondu avec l'opposé (1/a ;
  −1/a, gardé pour a = 1). 3 par case.
- **2f1302fe** lire une abscisse : v0 (entiers) : signe oublié (−k) ; un trait de trop ou de moins (le zéro compté) ;
  v1 (demis) et v2 (quarts) : signe ; graduations comptées comme des unités (k) ; graduation prise pour 0,1 (k/10) ;
  v3 (tiers) : signe ; graduations comptées comme des unités (±a) ; fraction renversée (±3/a). 3 par case.
- **3b9d3ec2** distance à zéro (v0 : −a ; v1 : a ; v2 : −x décimal) : signe gardé ou ajouté (−a ; −x) ; 0. 2 par case
  (l'opposé est ici la bonne réponse ou le même nombre).
- **756bdbb7** écrire −a comme une soustraction : soustraction renversée (a − 0). 1 seule : 0 + a, 0 − (−a) ont la même
  valeur et ne se distingueraient pas.
- **a5418354** lire une abscisse en dixièmes : v0 : signe ; graduations comptées comme des unités (k) ; centièmes
  (k/100) ; v1 (entre −n−1 et −n) : dixièmes comptés vers la droite depuis −n (−n + k/10) ; dixièmes comptés depuis
  −(n+1) vers la droite (−n − 1 + k/10, gardé pour k = 5) ; signe oublié. 3 par case.
- **c52836ad** traduire une situation : signe oublié (a, ou −altitude pour v1) dans les quatre variations ; v3
  (sous-sol) : rez-de-chaussée compté comme premier niveau (−(a+1)). 1 ou 2 par case : le contexte ne laisse que
  l'erreur de signe.
- **d4f38d30** v1 (A(x ; 0)) : case 1 → 0 (coordonnées inversées), −x (signe) ; case 2 → x (inversées). v2 (A(0 ; y)) :
  case 1 → y (inversées) ; case 2 → 0 (inversées), −y (signe). 1 ou 2 par case.
- **f7f22023** 0 − a : a (« on enlève le plus petit du plus grand ») ; 0 (« on ne peut pas enlever plus que rien »). 2.

### Question posée à David

Les deux phases 0 (17 modèles neufs ; erreurs prévues des 8 modèles repris) : oui ? Recommandation : oui.

### Réponse de David (2026-12-18)

« oui » : les deux phases 0 validées telles quelles.

## Lot des modèles : écriture (2026-12-18)

- Worktree `../ubumaths-wt-series-5e-relatifs`, branche `feat/series-5e-relatifs`. Générateur
  `docs/wip/questions/series-5e-relatifs.py` → `scripts/questions/5e-series-relatifs/` : **17** modèles, `grades:
['5']`, brouillons, `intent` course/method (rien pour A1, P1, P2), rangement = nœud du point.
- Vérifié : `question:specs` 17/17 code 0, specs vertes, sans avertissement ; A1 : tous les tirages parcourus (180
  cases), aucune erreur égale à la réponse ni deux erreurs égales ; simulation contre la prod : 17 à créer, 0 déjà en
  base ; créés en base locale (copie) ; aperçu admin de C3, M1, A1, P2, C7 : 0 erreur de console, droite graduée et
  repère justes (carte en miroir sous WebKit : capture, pas défaut).
- Ordres affichés (`ranger-attendus.ts`) : M3 `['2', '0', '1']` (v0, v1) ; M6 `['3', '0', '1', '2']` ; P2 v2
  `['4', '0', '1', '2', '3']`.
- Écarts à la phase 0 : A1 v1 (−0,b) n'a qu'une erreur à gauche (0 : bornes inversées et opposé se confondent) ; A1
  n'a pas de consigne commune (« Encadre ce nombre par deux nombres entiers qui se suivent. » porte la demande, hors
  de la liste fermée) ; P2 nomme Brest, Oslo, Moscou et des prénoms fictifs (Alix, Noé, Sami).

## Erreurs prévues des modèles publiés : écriture (2026-12-18)

- Générateur `docs/wip/questions/series-5e-relatifs-erreurs.py`, instantané `scripts/questions/5e-series-relatifs-publies/`
  → `scripts/questions/5e-series-relatifs-erreurs/` : 8 modèles, **44** erreurs prévues, une spec `incorrect` par
  erreur ; lot `relatifs-erreurs-5`.
- Vérifié : tous les tirages parcourus (2 155) ; gardes `{{if}}` : 0f182533 (inverse pour a = 1 → nombre recopié),
  a5418354 v1 (k = 5 → signe) ; `question:specs` 8/8 code 0, plus aucun « aucune erreur prévue » ; contrôle : seuls
  `expectedErrors` et les specs ajoutées changent ; simulation `update-published-questions` : 8 cibles, specs vertes
  sur le nouveau contenu, rouges sur l'actuel.

## Rangement en prod (2026-12-18)

- `create-questions --publier` lancé par David sur le worktree : 17 brouillons créés, ids écrits dans les fichiers
  (vérifié en prod : 17 `draft`, sans nœud).
- `migration-rangement.ts --nom 5_series_relatifs` → `20261218122802_questions_5_series_relatifs_rangement_tags.sql`
  - fixture ; test `migrations-rangement-tags` vert avec, **rouge sans** (5 échecs ; fichier écarté puis remis, à
    l'identique).
- `security-auditor` : aucun finding bloquant (17 ids seulement, corps identique au gabarit des priorités, statut et
  `updated_at` inchangés, rollback gardé). Question d'accès : personne ne lit rien de neuf, personne ne perd d'accès.
- Migrations en attente en prod (lu le 2026-12-18) : seule `20261218122802`.
- Fusion de `origin/main` : conflit dans le commentaire d'usage de `update-published-questions.ts`, tous les lots
  gardés (`relatifs-erreurs-4` d'une autre session, `relatifs-erreurs-5`) ; simulation du lot refaite : 8 cibles.
- Fichier des séries : simulation contre la prod sur une copie, 16 séries, 110 items (97 questions, 4 cartes, 9 de
  Préparation) ; seuls refus : les 17 brouillons pas encore publiés.

## Après le merge de #4244 (2026-12-18)

- Deux conflits avec `main` dans le commentaire d'usage de `update-published-questions.ts` (lots d'autres sessions) :
  tous les lots gardés, simulation du lot refaite (8 cibles). Mergée le 2026-12-18 à 13:03 UTC.
- Prod : `20261218123319` (relatifs de 4e) déjà appliquée, la nôtre (`20261218122802`) non : `db push --include-all`.

## Publication et fichier des séries (2026-12-18)

- `update-published --lot relatifs-erreurs-5 --publier` (David) : 8/8 ; simulation relancée : « identique », 169/169
  specs vertes sur le contenu prod.
- Relecture des 17 brouillons par David (aucun avis « À revoir » en base) ; `publier-lot --publier` (David) : 17/17,
  vérifié en prod.
- Fichier des séries généré dans le worktree `series-5e-relatifs-fichier` ; simulation prod : 16 séries prêtes, 0 refus,
  0 chapitre lié. Essai local : modèle « Nombres relatifs 5e (essai) » (`5e5e0000-…-0011`, prof local) lié à un
  chapitre de 6B West Bay (`…-0012`), section Préparation du modèle (`…-0013`) ; 17 brouillons locaux publiés en SQL ;
  16 enregistrées, 16 rattachées, 16 publications ; relance : 0 écrit ; capture prof : 0 erreur de console (une
  seconde « Préparation » vide, celle semée par trigger, sans importance).
- `creer-series-chapitre --publier` (David) : 16 enregistrées, 16 rattachées, 0 publication (0 chapitre lié) ; ids et
  `base` écrits dans le fichier. Vérifié en prod : 16 `chapter_series` du modèle, 16 séries distinctes, parties « Les
  nombres relatifs » et « Se repérer dans le plan », seule la Préparation sans notion ni partie (en section).
- #4258 mergée (fichier avec ids). Ligne de 4e « Préparations à revoir » (ch. 1, Relatifs) gardée ouverte, décision de
  David : les Cours publiés ici portent sur le sens et l'ordre, la Préparation de 4e attend ceux de l'addition et de la
  soustraction (5e, ch. 4). Chantier clos, journal archivé.
