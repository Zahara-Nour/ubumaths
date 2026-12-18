# Chantier `series-5e-priorites` — séries « Je vérifie que j'ai compris », Priorités opératoires (5e)

## Reprendre ici

_Mis à jour le 2026-12-18, après #4237 : chantier clos, journal archivé._

- **État** : clos : 17 modèles neufs publiés, 17 modèles repris complétés d'erreurs prévues (186), 20 séries écrites
  en prod et rattachées au modèle (#4234, #4237) · **Prochaine action** : aucune (chapitre suivant : `/series-chapitre
5`, ch. 2) · **En attente de David** : rien · **Pièges en cours** : 0 chapitre de classe lié (aucune publication
  tant qu'une classe n'est pas liée) · **Worktree / branche** : aucun.

---

## Chapitre (prod, lecture seule, 2026-12-18)

- Modèle de chapitre **« Calculer dans le bon ordre : les priorités opératoires »**,
  `408d79e6-9957-4925-9077-c3815ef8d912`, grades `5`, `draft`. Chapitres de classe liés : **0**. Aucune série
  rattachée. Nom court du niveau : « 5e ».
- 14 points reliés. Arbre (`curriculum_points.node_id`) : 5-001, 5-002 → « Décimaux : calculs » (notion) ; 5-003 →
  « division » (sous « Décimaux : calculs ») ; 5-004, 5-007 → « Entiers : priorités opératoires » (notion) ; 5-005,
  5-116, 5-117, 5-006, 5-118 → « écriture d'une expression » (sous les priorités) ; 5-008 → « distributivité » (sous
  « Entiers : multiplication ») ; 5-011, 5-100, 5-104 → « Variables et instructions » (Algorithmique).
- BO : ni démonstration ni approfondissement ; prolongement possible (nombres premiers) hors chapitre.

## Inventaire (prod, publiés, 2026-12-18)

25 modèles de 5e publiés sur les 14 points, tous lus variation par variation (export dans le scratchpad), aucun
brouillon. **Aucun Cours, aucune Méthode** au sens du bloc (ab4cf356, eb5ecee6, 60ad8893 sont des choix sans
calcul, rangés en Méthodes). Voisins : 25c02016 et 78feafed (4e, écriture d'une expression) ; 6e et CM pour la
Préparation.

| Point | Modèles publiés (id8)                                  |
| ----- | ------------------------------------------------------ |
| 5-001 | eb5ecee6, c241cf63, 2aae946c (6e/5e), 60ad8893 (6e/5e) |
| 5-002 | ab4cf356                                               |
| 5-003 | 49e31496, 9c7978da                                     |
| 5-004 | 5007877e, 8e571049                                     |
| 5-005 | d9811133                                               |
| 5-116 | c7fc49c4                                               |
| 5-117 | 091c2784                                               |
| 5-006 | 2f1657b0                                               |
| 5-118 | 8df8ba2b                                               |
| 5-007 | e5cf940b, 7d004582, 2250fe9f                           |
| 5-008 | 2de1b93d, 294c4316, 053391dc, 98c41bde, a869c2c1       |
| 5-011 | d01396e6                                               |
| 5-100 | 5768bed7                                               |
| 5-104 | 55615796                                               |

**Erreurs prévues** (`question:specs --file` sur l'export, toutes les specs vertes) : sans erreur prévue, parmi les
modèles retenus : 053391dc 091c2784 2250fe9f 2de1b93d 49e31496 5007877e 55615796 7d004582 8e571049 98c41bde
9c7978da a869c2c1 c241cf63 c7fc49c4 d9811133 e5cf940b (16 de 5e) et 78feafed (4e). Choix sans case à saisie
(rien à recevoir) : 2f1657b0, 8df8ba2b, 25c02016, ab4cf356, eb5ecee6, 60ad8893 ; 5768bed7 (tortue).

## Découpage et composition (validations 1 et 2, proposés le 2026-12-18)

Données : [`questions/series-5e-priorites-composition.py`](../../wip/questions/series-5e-priorites-composition.py). Page à
cocher par série : https://claude.ai/artifact/Dt3hmqSHTtBYquvcnz2T5J (capacité `db`).

| Partie                         | Groupes (rangement) · types                                                                                                                          | Séries | À écrire |
| ------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------- | ------ | -------- |
| 1. Priorités opératoires       | Calculer avec les priorités (Entiers : priorités opératoires) C M A · Écrire un calcul en une ligne (écriture d'une expression) C M A P · Bilan (18) | 8      | 9        |
| 2. Distributivité              | Distributivité (distributivité) C M A · Bilan (10)                                                                                                   | 4      | 5        |
| 3. Problèmes avec des décimaux | Diviser par un décimal (division) C M A · Choisir et contrôler (Décimaux : calculs) M P · Bilan (13)                                                 | 6      | 5        |
| 4. Programmes                  | Programmes (Variables et instructions) Algorithmes, sans bilan                                                                                       | 1      | 0        |
| Préparation                    | Calculer avec des parenthèses en 6e : e0f6b04e ×2, 6ca011c9, 26d4c7c5, bf774c82, 571ca739, 26aceb03                                                  | 1      | 0        |

20 séries, **121 questions** dans le bloc (compte du script), plus 4 cartes ; **17 modèles à écrire**
(`grades: ['5']`) : 4 cartes (priorités, nommer un calcul, distributivité, diviser par un décimal), 3 vrai/faux,
7 Méthodes, 3 Applications (parenthèses et priorités mêlées ; développer pour calculer ; diviser par un décimal).

### Questions posées à David

1. Découpage et composition : oui ? Recommandation : oui.
2. 25c02016 et 78feafed (4e) dans des séries de 5e, `niveauxAcceptes: ["4"]` ? Recommandation : oui.
3. d01396e6 (diviseurs et multiples avec un programme, 5-011) laissé au ch. 5 ? Recommandation : oui.
4. Erreurs prévues des 16 modèles de 5e repris (et 78feafed) : les compléter dans ce chantier, phase 0 à part ?
   Recommandation : oui.
5. Préparation « Calculer avec des parenthèses en 6e », `niveauxPreparation: ["6"]` ? Recommandation : oui.

### Réponse de David (2026-12-18)

« oui », en réponse au message qui reprenait la composition et les cinq recommandations : composition validée ;
**2. oui** (`niveauxAcceptes: ["4"]` pour 25c02016 et 78feafed) ; **3. oui** (d01396e6 au ch. 5) ; **4. oui**
(erreurs prévues des 17 modèles repris dans ce chantier, phase 0 à part) ; **5. oui** (`niveauxPreparation: ["6"]`).

## Lot des modèles : phase 0 (proposée le 2026-12-18)

17 modèles neufs, en brouillon, `grades: ['5']`, un point de 5e par modèle, rangement = nœud du point (vérifié :
chaque point est sur ce nœud). Formes : **Cours** = 4 cartes (`courseCard`, chacune un modèle à part, non
évaluable) et 3 vrai/faux ; **Méthodes** = choix **simple** de la démarche, sans calcul, ou étapes à ranger ;
**Applications** = 3 modèles à saisie. Chaque variation a un coup de pouce. Énoncés selon
[enonces-redaction.md](../../pratiques/enonces-redaction.md) : consigne commune en `exerciseInstruction`
(`Calcule.`, `Calcule astucieusement.`), l'énoncé ne garde que la formule. Titres distincts des modèles de la prod
(grepés le 2026-12-18 : aucun pris). Question d'accès : personne ne lit rien de neuf (brouillons, visibles des seuls
admin et prof).

Rangement : 5-004, 5-007 → « Entiers : priorités opératoires » ; 5-006, 5-116 → « écriture d'une expression » ;
5-008 → « distributivité » ; 5-003 → « division ».

**A. Calculer avec les priorités**

1. C1 « Cours : les priorités opératoires », carte : d'abord les parenthèses, puis × et ÷, puis + et − ; à priorité
   égale, de gauche à droite ; exemple 20 − 2 × (3 + 4) = 20 − 2 × 7 = 20 − 14 = 6. (5-007)
2. C2 « Cours : vrai ou faux sur les priorités opératoires », 4 var. : « 5 + 3 × 4 = 32 » (faux, 17) ;
   « 20 − 8 − 2 = 14 » (faux, 10) ; « 24 ÷ 4 × 2 = 12 » (vrai) ; « 3 × (2 + 5) = 3 × 2 + 5 » (faux), nombres
   tirés ; la correction refait le calcul dans le bon ordre. ×3 (5-007)
3. M1 « Méthode : quel calcul faire en premier », 4 var. (a − b × c → b × c ; a × (b + c) → b + c ; a − b + c →
   a − b ; a ÷ b × c → a ÷ b), choix simple parmi les trois calculs de deux nombres voisins et « on ne peut pas
   savoir » ; une seule priorité possible par calcul. ×2 (5-007)
4. M2 « Méthode : les étapes d'un calcul avec priorités », 3 étapes à ranger : 30 − 4 × (2 + 3) → « 2 + 3 = 5 »,
   « 4 × 5 = 20 », « 30 − 20 = 10 » ; 2 var. (avec parenthèses ; sans : 30 − 4 × 2 + 3), nombres tirés. ×1 (5-004)
5. A1 « Calculer avec des parenthèses et des priorités », `Calcule.`, 3 var. : a + b × (c − d) ; (a + b) × c − d ;
   a × b − (c + d) ÷ e (quotient entier), entiers, résultat positif. Erreurs prévues (3 par case) : de gauche à
   droite ; parenthèses oubliées ; produit (ou quotient) fait avant les parenthèses. ×2 (5-007)

**B. Écrire un calcul en une ligne**

1. C3 « Cours : nommer un calcul », carte : un calcul porte le nom de sa **dernière** opération (somme, différence,
   produit, quotient) ; termes d'une somme, facteurs d'un produit ; 3 + 4 × 5 est une somme (termes 3 et 4 × 5),
   (3 + 4) × 5 un produit (facteurs 3 + 4 et 5). (5-006)
2. M3 « Méthode : faut-il des parenthèses ? », 3 var. : « Ajoute a à b, puis multiplie le résultat par c » → oui,
   sinon la multiplication passerait avant ; « Multiplie a par b, puis ajoute c » → non, la multiplication est déjà
   faite en premier ; « Soustrais b de a, puis divise le résultat par c » → oui ; choix simple, 4 options
   (oui/non, chacune avec sa raison), nombres tirés. ×2 (5-116)
3. M4 « Méthode : quelle opération regarder pour nommer un calcul », 2 var. (7 × (8 − 3) ; 7 + 8 ÷ 2), choix
   simple : la dernière effectuée (pièges : la première écrite ; celle entre parenthèses ; la prioritaire). ×1
   (5-006)

**C. Distributivité**

1. C4 « Cours : la distributivité », carte : k × (a + b) = k × a + k × b et k × (a − b) = k × a − k × b ; dans
   un sens on développe, dans l'autre on factorise ; 7 × 102 = 7 × 100 + 7 × 2 = 714 ; 23 × 7 + 23 × 3 = 23 × 10 = 230. (5-008)
2. C5 « Cours : vrai ou faux sur la distributivité », 4 var. : « 5 × (4 + 3) = 5 × 4 + 3 » (faux) ;
   « 6 × 7 + 6 × 3 = 6 × 10 » (vrai) ; « 8 × 99 = 8 × 100 − 8 » (vrai) ; « 4 × 3 + 4 × 5 = 4 × 15 » (faux),
   nombres tirés. ×3 (5-008)
3. M5 « Méthode : factoriser pour calculer astucieusement », 2 var. (37 × 8 + 37 × 2 ; 37 × 12 − 37 × 2), choix
   simple : 37 × (8 + 2) (pièges : 37 × 8 × 2 ; (37 + 37) × (8 + 2) ; 37 × 8 + 2), nombres tirés. ×1 (5-008)
4. M6 « Méthode : développer pour calculer de tête », 2 var. (15 × 102 → 15 × 100 + 15 × 2 ; 15 × 99 →
   15 × 100 − 15), choix simple (pièges : 15 × 100 + 2 ; 15 × 10 × 2 ; 15 × 100 × 2), nombres tirés. ×2 (5-008)
5. A2 « Calculer astucieusement en développant », `Calcule astucieusement.`, 3 var. : k × (10 + c) ; k × 101 ou
   k × 102 ; k × 99 ou k × 98, entiers. Erreurs prévues : second produit oublié (k × 100 + 2) ; signe de la
   compensation inversé (k × 100 + k pour × 99) ; k × 10 + c. ×2 (5-008)

**D. Diviser par un décimal**

1. C6 « Cours : diviser par un nombre décimal », carte : on multiplie le dividende **et** le diviseur par 10, 100…
   pour que le diviseur soit entier, le quotient ne change pas ; 4,5 ÷ 0,3 = 45 ÷ 3 = 15 ; diviser par 0,1, c'est
   multiplier par 10. (5-003)
2. C7 « Cours : vrai ou faux sur la division par un décimal », 3 var. : « 7,2 ÷ 0,9 = 72 ÷ 9 » (vrai) ; « diviser
   par 0,5 donne un nombre plus petit » (faux, c'est doubler) ; « 6 ÷ 0,1 = 0,6 » (faux, 60), nombres tirés. ×2
   (5-003)
3. M7 « Méthode : rendre le diviseur entier », 2 var. (5,6 ÷ 0,07 → 100 ; 4,8 ÷ 0,6 → 10), choix simple (pièges :
   l'autre puissance de 10 ; 1 000 ; « on ne multiplie que le diviseur »), nombres tirés. ×2 (5-003)
4. A3 « Diviser par un nombre décimal », `Calcule.` pour v0-v1, 3 var. : entier ÷ décimal (12 ÷ 0,4) ; décimal ÷
   0,5 ou 0,25 ; contexte (V L versés dans des bouteilles de 0,75 L ou 1,5 L : combien de bouteilles ?), quotients
   entiers ou à une décimale. Erreurs prévues : diviseur seul multiplié (12 ÷ 4 = 3) ; quotient 10 fois trop petit
   ou trop grand ; ÷ 0,5 traité comme ÷ 2. ×3 (5-003)

Bilans : chaque neuf évaluable y entre selon la composition : partie 1 → A1, C2, M1, M2, M3, M4 ; partie 2 → A2 ×2,
C5, M5, M6 ; partie 3 → A3 ×2, C7, M7.

## Erreurs prévues des modèles publiés : phase 0 (proposée le 2026-12-18)

17 modèles repris (16 de 5e, 78feafed de 4e), une case par variation, **toutes** les variations. Trois erreurs par
case, avec message au tutoiement et spec `incorrect` ; parcourues par script sur les tirages pour qu'aucune ne tombe
sur la bonne réponse ni sur une autre erreur de la case (sinon garde `{{if}}`). Ensuite : export,
`update-published-questions.ts` en simulation, lancé par David.

**Priorités** (8e571049, 5007877e, 2250fe9f, 7d004582, e5cf940b ; ex. 5 + 3 × 4 ; 20 − (6 + 3) ; 24 ÷ 4 × 2 ;
9 − 2 + 3) : calcul de gauche à droite ((5 + 3) × 4) ; un terme oublié (3 × 4) ; × lu comme + (5 + 3 + 4) ;
parenthèses oubliées (20 − 6 + 3) ; à priorité égale, l'opération de droite faite d'abord (24 ÷ 8 ; 9 − 5) ;
deux produits : un seul calculé (a × b + c puis × d).

**Traduire en une expression** (c7fc49c4, 091c2784, d9811133, 78feafed ; ex. « ajoute 3 à 5, puis multiplie par
2 ») : parenthèses oubliées (5 + 3 × 2) ; parenthèses mal placées (5 + (3 × 2), 2 × (n × a + b) sans la dernière
étape) ; opérations dans l'ordre inverse (3 + 5 × 2 → 2 × 5 + 3 pour une différence ou un quotient : 4 − 9 au lieu
de 9 − 4) ; calcul effectué au lieu d'être écrit (16).

**Distributivité** (053391dc, 98c41bde, a869c2c1 ; ex. 7 × 4 + 6 × 7 = 70) : un seul produit (28) ; facteur
commun ajouté (7 + 10 = 17) ; zéro de trop ou de moins (700, 7) ; a869c2c1 (décimaux, 3,5 + 6,5) : virgule mal
placée. 2de1b93d (factoriser a × b + a × c) : facteur commun oublié (b + c), facteur écrit deux fois
(a(ab + ac)), signe changé (a(b − c)).

**Diviser par un décimal** (49e31496, 9c7978da ; ex. 1,2 ÷ 0,04 ; 3,5 ÷ 0,01) : diviseur seul rendu entier
(1,2 ÷ 4 = 0,3) ; quotient un rang trop petit ou trop grand (3 ; 300) ; ÷ 0,01 traité comme × 0,01 (0,035).

**Problèmes à deux opérations** (c241cf63 ; ex. 3 cahiers à 1,25 € et une trousse à 4,80 €) : le produit oublié
(1,25 + 4,80) ; seule la première étape (3,75) ; v2 (partage du reste) : partage avant de retirer ; v3 : un seul
morceau retiré.

**Programme** (55615796, 5-104 ; ex. x = 5, dire (x + 3) × 2) : × fait avant + (5 + 3 × 2 = 11) ; x oublié dans
le second terme (v1 : x + a au lieu de x + x × a) ; v2 : soustraction et addition inversées.

### Question posée à David

Les deux phases 0 (17 modèles neufs ; erreurs prévues des 17 modèles repris) : oui ? Recommandation : oui.

### Réponse de David (2026-12-18)

« je valide » : les deux phases 0 validées telles quelles (17 modèles neufs ; erreurs prévues des 17 repris).

## Lot des modèles : écriture (2026-12-18)

- Worktree `../ubumaths-wt-series-5e-priorites`, branche `feat/series-5e-priorites`, PR #4234. Générateur
  `docs/wip/questions/series-5e-priorites.py` → `scripts/questions/5e-series-priorites/` : **17** modèles, `grades:
['5']`, brouillons, `intent` course/method, rangement = nœud du point.
- Vérifié : `question:specs` 17/17 code 0, specs vertes, sans avertissement ; tirages de A1, A2, A3 parcourus (14 942) :
  aucune erreur égale à la réponse ni deux erreurs égales dans une case ; simulation contre la prod : 17 à créer,
  0 déjà en base ; créés en base locale (copie) ; aperçu admin de M2, A3, C1, M7 : 0 erreur de console.
- Corrigé après l'aperçu : formule centrée au milieu d'une phrase (« Pour calculer $$…$$, range… ») → formule dans
  la ligne, 10 énoncés (M2, M4, M5, M6, M7).
- Écarts à la phase 0 : M1 n'a que 3 options (deux calculs voisins + « on ne peut pas savoir ») ; A3 garde `Calcule.`
  en consigne de modèle, sa v2 (bouteilles) est une phrase à trou ; A3 : « quotient 10 fois trop petit » écarté (il
  égale « diviseur seul rendu entier »).
- Ordre affiché des étapes de M2 (`ranger-attendus.ts`, variables des specs) : `['2', '0', '1']`.

## Erreurs prévues des modèles publiés : écriture (2026-12-18)

- Générateur `docs/wip/questions/series-5e-priorites-erreurs.py`, instantané `scripts/questions/5e-series-priorites-publies/`
  → `scripts/questions/5e-series-priorites-erreurs/` : 17 modèles, **186** erreurs prévues (trois par case, toutes
  les variations), une spec `incorrect` par erreur ; lot `priorites-erreurs-5`.
- Vérifié : `question:specs` 17/17 code 0, plus aucun « aucune erreur prévue » ; contrôle : seuls `expectedErrors` et
  les specs ajoutées changent ; tous les tirages parcourus (gardes `{{if}}` exactes) ; simulation : 17 cibles, seuls
  `variations` et `testSpecs` changent. Quand aucune candidate ne convient sur un tirage, la place reprend la première
  erreur (doublon inerte, même message).

## Rangement en prod (2026-12-18)

- `create-questions --publier` lancé par David sur le worktree : 17 brouillons créés, ids écrits dans les fichiers.
- `migration-rangement.ts --nom 5_series_priorites` → `20261218113203_questions_5_series_priorites_rangement_tags.sql`
  - fixture ; test `migrations-rangement-tags` vert avec, **rouge sans** (5 échecs ; fichier écarté puis remis, diff
    vide).
- `security-auditor` : aucun finding bloquant (17 ids seulement, UPDATE du nœud et INSERT des tags, gardes tout ou
  rien, statut et `updated_at` inchangés ; même gabarit que la migration 6e déjà passée). Question d'accès :
  personne ne lit rien de neuf, personne ne perd d'accès.

## Fichier des séries : essai local (2026-12-18)

- Générateur `docs/wip/questions/series-5e-priorites-fichier.py` (composition + ids lus en prod) ; copie d'essai avec
  les ids locaux : 20 séries, 132 items (121 questions + 4 cartes + 7 de Préparation).
- Base locale : modèle « Priorités opératoires 5e (essai) » (`5e5e0000-…-0001`, prof local), chapitre dans « 6B West
  Bay » (pas de classe de 5e en local), lien, section « Préparation » du modèle (recopiée par trigger) ; les 17
  brouillons locaux publiés par SQL. Enregistrées, rattachées, publiées ; une relance n'écrit rien ; page du prof
  (`pnpm voir … --compte prof --ordi`) : Préparation, parties, groupes, bilans, 0 erreur de console.

## Prod après le merge de #4234 (2026-12-18)

- `pnpm db:migrate` lancé par David : seule `20261218113203` appliquée (vérifié avant : aucune autre en attente).
  Vérifié en prod : 17 brouillons, chacun sous son nœud avec son point.
- `update-published-questions.ts --lot priorites-erreurs-5 --publier` lancé par David : 17 modifiés, relus conformes.
  Vérifié en prod : 17 publiés, 61 cases, **186** erreurs prévues, 0 case à saisie sans erreur.

## Publication et séries (2026-12-18)

- David : « je valide » (relecture des 17 brouillons). `publier-lot.ts` en simulation : 17 passent ; David a lancé
  `--publier` : 17/17 publiés (statut relu).
- Fichier `scripts/series/chapitres/5-priorites-operatoires.json` (worktree `series-5e-priorites-fichier`) : simulation
  contre la prod, 20 séries prêtes, 0 refus ; David a lancé `--publier` : 20 enregistrées, 20 rattachées au modèle,
  0 publication (aucun chapitre de classe lié). Vérifié en prod : 20 rattachements, 19 séries typées avec notion et
  partie, 1 de Préparation. #4237 mergée.
- En route : le `main` local portait un commit non poussé d'une autre session (`series-4e-relatifs`) que le pre-push
  refusait ; mon commit de journal attendait derrière. Prévenue, la session l'a retiré ; aucun geste de ma part.
