# Chantier `series-1gen-geometriques` — séries « Je vérifie que j'ai compris », les suites géométriques (1re générale)

## Reprendre ici

_Mis à jour le 2026-12-17, relecture validée, fichier des séries prêt._

- **État** : 9 brouillons rangés, relus et validés par David (« je valide ») ; fichier des séries
  `scripts/series/chapitres/1_GEN-geometriques.json` généré (`series-1gen-geometriques-fichier.py` : 17 séries,
  129 items = 125 questions + 4 cartes) ; simulation prod : seuls refus, les 9 brouillons ; essai local OK (17
  enregistrées, rattachées, publiées ; relance sans écriture ; page du chapitre vue, 0 erreur de console) ·
  **Prochaine action** : publication vérifiée → simulation prod → `creer-series-chapitre --publier` (David, chemins
  absolus du worktree) → vérifier en prod, commiter les ids, PR, merge ; puis finir (journal archivé, journal
  d'année, Préparations) · **En attente de David** : `publier-lot.ts --dir scripts/questions/1gen-series-geometriques
--publier` (dépôt principal) · **Pièges** : modèle de chapitre en brouillon, lié à 0 chapitre de classe (0
  publication attendue) · **Worktree** : `../ubumaths-wt-series-1gen-geometriques-fichier` (branche
  `feat/series-1gen-geometriques-fichier`).

---

## Chapitre (prod, lecture seule, 2026-12-16)

- Modèle de chapitre **« Évoluer au même taux : les suites géométriques »**, `c26b9e6b-1987-47a0-bb5f-8656d2a41e23`,
  grades `1_GEN`, brouillon. Chapitres de classe liés : **0**. Aucune série rattachée. Nom court : « 1ère G ».
- 12 points reliés. Arbre : Suites (bfe69202) › Suites géométriques (c90700c5) : 030, 039, 057 ; › définition
  (4ed9009f) : 028 ; › terme général (c89e6615) : 029 ; Suites › Généralités sur les suites › représentation graphique
  (320aaed2) : 031, 041, 058 ; Suites › Modèles d'évolution (2e8fffa8) › seuil (a751dbea) : 044, 061 ; Fonctions ›
  Fonction exponentielle › croissance et décroissance exponentielles (9e567f65) : 038, 056.
- BO (`1_GEN.md`, « Variation exponentielle », partie discrète) : suites géométriques **à termes strictement
  positifs** (récurrence, terme de rang n, sens de variation, représentation) ; ni démonstration ni algorithme ; seuil
  par le calcul (termes successifs, pas de logarithme) ou avec un outil numérique (tableur). Notation u(n) avant u_n.
  Situations : élimination d'une substance, Sierpinski, intérêts composés, emprunt, dette, Malthus, rumeur, R0.
- Chapitre voisin : `1_SPE-suites.json` (partie géométrique de 1re spé), et le ch. 1 de 1re G (variation linéaire),
  dont on garde la structure (suites, représentation, modéliser + seuil).

## Inventaire (prod, publiés, 2026-12-16)

81 candidats exportés (1re G, 1re spé, 1re techno, Tle techno, 2de) et lus variation par variation (scratchpad) ;
46 retenus, `question:specs` sur chacun : specs et tirages tous verts.

**Erreurs prévues absentes** (15 modèles retenus, 12 après la correction de la composition plus bas, variations retenues, à compléter dans le lot) : 0b5c3db6 (v1 à v4),
1a82af47 (v3), 27d77564 (v1, v2), 5394f049 (v1, v2), 727fb88a (v1), 7314d829 (v1 à v3), 92120570 (v2), aeb1389d
(v3, v4), b6753dff (v1, v2), c4887e49 (v1 à v3), cf51cb93 (v1), e0f3ac2f (v1, v2), e8f08a19 (v1 cases 1 et 2, v2,
v5, v6), f15045ec (v1, v2), fc921674 (v1).

Manquent : les Méthodes (raison, terme de rang donné, arithmétique ou géométrique, seuil en étapes), le Cours de la
représentation graphique, un vrai/faux de la croissance exponentielle, un seuil nu par les termes successifs, un
problème sur les situations du BO (Sierpinski, rumeur, R0).

## Découpage et composition (validations 1 et 2, proposés le 2026-12-16)

Données : [`questions/series-1gen-geometriques-composition.py`](questions/series-1gen-geometriques-composition.py)
(séries, modèles × quantité, variations retenues, à écrire, notes, écartés). Page à cocher par série :
https://claude.ai/artifact/75oDeLFni2TKtkU2b4ArNe (capacité `db`).

| Partie                                    | Groupes · types (questions)                                                                                                                                            | Séries | À écrire |
| ----------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ | -------- |
| 1. Suites géométriques                    | Définition et sens de variation C (7 + carte) M (6) A (10) · Terme de rang n C (4 + carte) M (3) A (11) · Représentation graphique des termes C (3) A (8) · Bilan (18) | 9      | 3        |
| 2. Modéliser une croissance exponentielle | Reconnaître et modéliser C (6 + carte) M (6) P (11) · Seuil M (3) A (6) P (4) · Bilan (16)                                                                             | 7      | 5        |
| Préparation                               | Évolutions en pourcentage : c42c5055 (carte) · ab45b11e ×2 · c4372fd8 ×2 · 8b59ca4b ×2 · 8f3f3640 · 36abc642 (2de)                                                     | 1      | 0        |

17 séries, 130 questions (script de la composition ; 4 cartes non comptées). **8 modèles à écrire** (`grades:
['1_GEN']`) : M1 trouver la raison, quel calcul ; M2 terme de rang donné, quel calcul ; C1 représentation graphique
d'une suite géométrique ; C2 croissance exponentielle vrai/faux ; M3 arithmétique ou géométrique, quelle raison ;
P1 motifs, rumeur et épidémie ; M4 seuil d'une suite géométrique (étapes) ; A1 seuil par les termes successifs.

Titres : les groupes du ch. 1 portent les mêmes noms (« Définition et sens de variation », « Seuil »…) → titre
`1ère G · <partie courte> · <groupe> · <type>`, parties courtes « Géométriques » et « Croissance exponentielle ».

Rangement : Définition et sens de variation → Suites géométriques ; Terme de rang n → terme général ; Représentation
→ représentation graphique ; bilan 1 → Suites (nœud commun, lu en base). Reconnaître et modéliser → Modèles
d'évolution (proposé, question 4 : son nœud naturel, croissance et décroissance exponentielles, est sous Fonctions et
n'a aucun ancêtre commun avec seuil) ; Seuil → seuil ; bilan 2 → Modèles d'évolution.

Écartés : exponentielle e^(kt) (1re spé) ; fonctions a^x, ordres de grandeur, taux moyen (ch. 6) ; sommes de termes ;
démonstrations et algorithmes ; raisons négatives ; seuil par le logarithme ; doublons de 1re spé.

### Questions posées à David (2026-12-16)

1. Découpage et composition : oui ? Recommandation : oui.
2. `niveauxAcceptes` : `1_SPE`, `1_TECHNO`, `T_TECHNO`, `2` ; Préparation `niveauxPreparation: ["2"]` ?
   Recommandation : oui.
3. Erreurs prévues des 15 modèles publiés repris : dans ce chantier, avec une phase 0 à part ? Recommandation : oui.
4. « Reconnaître et modéliser » rangé sous « Modèles d'évolution » (comme au ch. 1), pour que le bilan 2 ait une
   notion ? Recommandation : oui.

### Réponse de David (2026-12-16)

« Je valide » : découpage et composition, `niveauxAcceptes` (`1_SPE`, `1_TECHNO`, `T_TECHNO`, `2`) et
`niveauxPreparation: ["2"]`, erreurs prévues des publiés dans ce chantier avec une phase 0 à part, « Reconnaître et
modéliser » rangé sous Modèles d'évolution.

### Correction de la composition après la validation (2026-12-16, à valider)

En relisant les variables des modèles pour la phase 0 des erreurs : **6 modèles empruntés tirent des premiers termes
ou des raisons négatifs**, hors BO (termes strictement positifs). Écartés : `cea65372` et `fcf1057e` (reconnaître une
suite géométrique, 1re spé), `727fb88a` et `cf51cb93` (terme de rang donné, 1re spé), `e67b1cbd` v3 et `fc921674` v1.
À la place, **A2** neuf (« Reconnaître une suite géométrique à termes positifs », 3 questions en Applications, 1 au
bilan 1). Terme de rang n · Applications passe de 11 à 7 questions, le bilan 1 de 18 à 17. Total : **17 séries,
125 questions, 9 modèles à écrire** (script de la composition). Erreurs prévues : 12 publiés au lieu de 15.

## Lot des modèles : phase 0 (validation 3, proposée le 2026-12-16)

Lot `scripts/questions/1gen-series-geometriques/`, générateur `docs/wip/questions/series-1gen-geometriques.py`.
Tous `grades: ['1_GEN']`, **un point** chacun (son nœud, lu en base : le point est sur ce nœud). Titres grepés en
prod : aucun pris. Règles d'énoncés ([enonces-redaction.md](../pratiques/enonces-redaction.md)) : phrase à trou,
consigne de la liste fermée en `exerciseInstruction`, termes positifs seulement, notation u(n) puis u_n. Cases
choix et vrai/faux : pas d'erreur prévue (outil n° 124), le piège de chaque option va dans la correction. Cases à
saisir : trois erreurs prévues par case, **passées par script sur tous les tirages** (aucune n'égale la bonne
réponse ni une autre erreur ; sinon garde `{{if}}`).

| Modèle                                                                         | Série                       | Forme · intention                    | Ce qu'il demande                                                                                                                                                                                                                                                                                                                                           | Point · nœud                                    |
| ------------------------------------------------------------------------------ | --------------------------- | ------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------- |
| M1 « Méthode : trouver la raison d'une suite géométrique, quel calcul ? »      | Déf. et sens · Méthodes     | choix simple · `method`              | 4 var. : deux termes consécutifs → u(n + 1) ÷ u(n) (pièges : différence, quotient inversé, produit) ; hausse de t % → 1 + t/100 (t, 1 + t, t/100) ; baisse de t % → 1 − t/100 (1 − t, t/100, 1 + t/100) ; u(n + 1) = k × u(n) → k                                                                                                                          | 028 · définition                                |
| M2 « Méthode : quel calcul pour un terme de rang donné (suite géométrique) ? » | Terme de rang n · Méthodes  | choix simple · `method`              | 3 var. : u(0), q → u(0) × q^20 (u(0) × 20q, u(0) + 20q, (u(0) × q)^20) ; u(1), q → u(1) × q^19 (u(1) × q^20) ; récurrence seule → passer par la forme explicite plutôt que vingt multiplications                                                                                                                                                           | 029 · terme général                             |
| C1 « Cours : représentation graphique d'une suite géométrique »                | Représentation · Cours      | flash, choix et vrai/faux · `course` | 4 var. : points isolés, non alignés ; q > 1 : ils montent de plus en plus vite ; 0 < q < 1 : ils descendent vers l'axe sans l'atteindre ; nuage qui monte de plus en plus vite → géométrique de raison > 1 (pièges : alignés, sur une droite, atteignent 0)                                                                                                | 031 · représentation graphique                  |
| A2 « Reconnaître une suite géométrique à termes positifs »                     | Déf. et sens · Applications | choix oui/non                        | 6 var., u(0) et raisons > 0 : u(n + 1) = q × u(n) (q entier ou décimal), u(n + 1) = u(n) ÷ k, hausse de p % → oui ; u(n + 1) = u(n) + r, u(n + 1) = q × u(n) + b → non ; liste de cinq termes positifs → oui ou non (écarts constants, ni l'un ni l'autre)                                                                                                 | 028 · définition                                |
| C2 « Cours : croissance exponentielle, vrai ou faux »                          | Reconnaître · Cours         | flash, vrai/faux · `course`          | 6 var. à vérité fixe : même multiplication à chaque étape = croissance ou décroissance exponentielle (V) ; +5 % par an pendant 10 ans = +50 % (F) ; −10 % par an finit par s'annuler (F) ; divisée par 2 chaque heure → raison 0,5 (V) ; doubler chaque année = croissance linéaire (F) ; l'exponentielle finit par dépasser toute croissance linéaire (V) | 038 · croissance et décroissance exponentielles |
| M3 « Méthode : suite arithmétique ou suite géométrique, quelle raison ? »      | Reconnaître · Méthodes      | choix simple · `method`              | 4 var., une situation → modèle et raison : +3 % par an → géométrique, 1,03 ; −20 % par an → géométrique, 0,8 ; +300 € par an → arithmétique, 300 ; double chaque jour → géométrique, 2 (pièges : raison 3, 0,03, 1,3, 0,2, géométrique de raison 300)                                                                                                      | 056 · croissance et décroissance exponentielles |
| P1 « Problème : motifs, rumeur et épidémie »                                   | Reconnaître · Problèmes     | saisie                               | 4 var. : Sierpinski, nombre de triangles à l'étape n (3^n, n de 3 à 6) ; Sierpinski, aire restante après n étapes (a × 0,75^n, arrondie) ; rumeur, nouvelles personnes au jour n (c × k^n) ; épidémie, nouveaux cas à la génération n (c × R0^n, R0 = 1,5 ; 2 ; 2,5). Erreurs : exposant n − 1 ; exposant n + 1 ; c × k × n (produit au lieu de puissance) | 056 · croissance et décroissance exponentielles |
| M4 « Méthode : seuil d'une suite géométrique (étapes) »                        | Seuil · Méthodes            | étapes à ranger · `method`           | 2 var. (croissance, décroissance) : écrire u(n) = u(0) × q^n ; calculer les termes successifs (calculatrice ou tableur) ; repérer le premier terme qui dépasse le seuil (ou passe en dessous) ; conclure dans le contexte. Pas d'erreur prévue (ordre)                                                                                                     | 044 · seuil                                     |
| A1 « Seuil d'une suite géométrique par les termes successifs »                 | Seuil · Applications        | saisie                               | 3 var. : u(n) = a × q^n, q entier (2, 3), plus petit n tel que u(n) > S ; q décimal (1,2 ; 1,5), à la calculatrice ; 0 < q < 1, plus petit n tel que u(n) < S. Erreurs : N − 1 (dernier rang avant le seuil) ; N + 1 ; la valeur u(N) au lieu du rang                                                                                                      | 044 · seuil                                     |

Quantités : M1, M2, C1, C2, M3, P1, A2 ×3 ; M4, A1 ×2 ; au bilan, un exemplaire de chacun (M1, M2, C1, A2 au bilan 1 ;
C2, M3, P1, M4, A1 au bilan 2).

## Erreurs prévues des modèles publiés : phase 0 (proposée le 2026-12-16)

Lot `scripts/questions/1gen-series-geometriques-erreurs/` (`export-question-templates.ts`, puis
`update-published-questions.ts --publier` lancé par David). Seuls `expectedErrors` et leurs specs changent (contrôle
par script). Variations retenues seulement, numérotées depuis 1 comme dans l'appli. Chaque erreur passée sur les
tirages par script ; une erreur qui égale la bonne réponse sur un tirage est gardée par un `{{if}}` ou retirée.

| Modèle                                 | Variations       | Erreurs prévues                                                                                                          |
| -------------------------------------- | ---------------- | ------------------------------------------------------------------------------------------------------------------------ |
| 0b5c3db6 raison à termes positifs      | v1, v2           | différence u(k + 1) − u(k) ; quotient inversé u(k) ÷ u(k + 1) ; v2 aussi 1 − q (le taux de baisse)                       |
|                                        | v3 (hausse t %)  | t/100 ; 1 + t ; t                                                                                                        |
|                                        | v4 (baisse t %)  | t/100 ; 1 + t/100 ; −t/100                                                                                               |
| 1a82af47 seuil sur un nuage            | v3               | N − 1 ; N + 1 (deux seulement : aucune autre erreur de lecture ne se prévoit)                                            |
| 27d77564 intérêts composés             | v1, v2           | intérêts simples C × (1 + n × t/100) ; un an de moins C × (1 + t/100)^(n − 1) ; les intérêts seuls C × (1 + t/100)^n − C |
| 5394f049 formule du terme général      | v1 (u(0) × ?)    | n × q ; q^(n − 1) ; q^(n + 1)                                                                                            |
|                                        | v2 (u(1) × ?)    | q^n ; (n − 1) × q ; q^(n + 1)                                                                                            |
| 7314d829 seuil par le calcul           | v1, v2, v3       | N − 1 ; N + 1 ; le rang trouvé en croissance linéaire (pourcentage ajouté au capital de départ chaque année)             |
| 92120570 rang où v dépasse u (tableur) | v2               | N − 1 ; N + 1 (deux seulement)                                                                                           |
| aeb1389d terme général d'une évolution | v3 (hausse)      | u(0) × (t/100)^n ; u(0) + u(0) × t/100 × n (linéaire) ; u(0) × (1 + t)^n                                                 |
|                                        | v4 (baisse)      | u(0) × (1 + t/100)^n (sens) ; u(0) × (t/100)^n ; u(0) − u(0) × t/100 × n (linéaire)                                      |
| b6753dff taux lu dans un tableau       | v1, v2           | 100 ± t (le coefficient × 100) ; t/100 ; l'écart en valeur absolue entre deux années                                     |
| c4887e49 terme général                 | v1 (u(0))        | (a × q)^n ; a × q^(n − 1) ; a + n × q (arithmétique)                                                                     |
|                                        | v2 (u(1))        | a × q^n ; a × q^(n + 1) ; a + (n − 1) × q                                                                                |
|                                        | v3 (placement)   | c × (t/100)^n ; c × (1 + n × t/100) (intérêts simples) ; c × (1 + t)^n                                                   |
| e0f3ac2f terme par la récurrence       | v1, v2           | a × q^(k − 1) ; a × q^(k + 1) ; a × q × k                                                                                |
| e8f08a19 lire sur un nuage             | v1 case 1 (u(0)) | u(1) (premier point pris au rang 1) ; un seul : aucune autre lecture fausse ne se prévoit                                |
|                                        | v1 case 2 (q)    | différence u(1) − u(0) ; quotient inversé u(0) ÷ u(1)                                                                    |
|                                        | v2 (lire u(k))   | u(k − 1) ; u(k + 1) (deux seulement)                                                                                     |
|                                        | v5, v6 (seuil)   | k − 1 ; k + 1 (deux seulement)                                                                                           |
| f15045ec terme par la forme explicite  | v1               | (a × q)^k ; a × q × k ; a × q^(k − 1)                                                                                    |
|                                        | v2 (village)     | c × (1 + k × (q − 1)) arrondi (linéaire) ; c × q^(k − 1) arrondi ; c × q × k arrondi                                     |

Cases où moins de trois erreurs : la raison est donnée dans la colonne (lecture d'un rang ou d'un terme : seules
les erreurs de décalage se prévoient).

## Journal

- 2026-12-16 : chapitre retrouvé (12 points, 0 série, 0 chapitre lié) ; 81 modèles exportés et lus, 46 retenus, specs
  vertes ; composition et page à cocher publiées.
- 2026-12-16 : « je valide » de David ; en préparant la phase 0 des erreurs, 6 modèles empruntés à termes négatifs
  écartés (A2 neuf) ; phases 0 du lot (9 neufs) et des erreurs prévues (12 publiés) proposées.
- 2026-12-17 : « oui » de David à la correction de la composition et aux deux phases 0.
- 2026-12-17 : 9 neufs écrits (`series-1gen-geometriques.py`) : specs vertes (9 × code 0), 1 850 tirages ; erreurs de
  P1 et A1 vérifiées sur tous les tirages (4 collisions corrigées : P1 v1 n ≥ 4, v2 n ≥ 2, v3 et v4 condition
  k^(n − 2) ≠ n ; A1 v2, v3 rang « linéaire » tenu à 2 rangs de N) ; simulation prod 9 à créer ; essai local, aperçu
  de P1 vu (iPhone, 0 erreur de console), texte rendu des 9 relu. Écart à la phase 0 : A2 a 7 variations (4 oui,
  3 non).
- 2026-12-17 : lot `-erreurs` (agent) : 12 publiés, 78 erreurs prévues, specs vertes (12 × code 0), 5 000 tirages
  par variation sans collision (gardes `{{if}}` : 0b5c3db6 v1, v2, e8f08a19 v1, 7314d829, e0f3ac2f v1, f15045ec v1),
  contrôle « seuls `expectedErrors` et `testSpecs` changent » OK, simulation prod 12 cibles. Écarts : ordre des
  erreurs changé là où la première sert de repli aux gardes ; b6753dff, écart entre 2023 et 2024.
- 2026-12-17 : PR #4210 mergée ; 9 brouillons créés en prod par David ; migration de rangement générée (9 rangés),
  test d'intégration vert.
- 2026-12-17 : erreurs prévues des 12 publiés écrites par David ; PR #4211 mergée (CI d'abord rouge sur un journal
  d'une autre session, corrigé sur `main`) ; migration appliquée par le `db:migrate` d'une autre session, rangement
  vérifié en prod.
- 2026-12-17 : relecture validée par David ; fichier des séries généré (17 séries, 129 items) ; simulation prod
  (refus : les 9 brouillons seuls) ; essai local (modèle « Suites géométriques (essai) » 9e090000…) OK.
