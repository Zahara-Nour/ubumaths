# Chantier `series-4e-relatifs` — séries « Je vérifie que j'ai compris », Relatifs (4e)

## Reprendre ici

_Mis à jour le 2026-12-18._

- **État** : chantier clos. 14 modèles neufs publiés, erreurs prévues de 7 publiés, 20 séries (18 du bloc + 2 de
  Préparation) rattachées au modèle de chapitre (#4236, #4245, #4248) · **Prochaine action** : aucune · **En attente
  de David** : ajout éventuel des Cours de la règle des signes à la Préparation de 2de « Tableaux de signes » ·
  **Pièges en cours** : 0 chapitre de classe lié · **Worktree / branche** : aucun.

---

## Chapitre (prod, lecture seule, 2026-12-18)

- Modèle de chapitre **« Prévoir le signe : multiplier et diviser les relatifs »**,
  `d309350c-7716-4447-9b15-158a947ef82e`, grades `4`, `draft`. Chapitres de classe liés : **0**. Aucune série.
- 7 points reliés : **4-082** (somme des opposés, « sommes »), **4-001** (multiplier, « produit »), **4-002** (diviser,
  « quotient »), **4-003** (enchaînement, notion « Relatifs : calculs » `d56d6f94`), **4-004** et **4-073**
  (vocabulaire, « écriture d'une expression » `e1e716d6`, sous « Entiers : priorités opératoires »), **4-065**
  (conditions simples, « instructions conditionnelles » `195147df`, branche « Algorithmique »).
- BO : « grâce à la distributivité, dans le cas où les deux facteurs sont négatifs » → une démonstration. Aucun
  prolongement → pas de « Pour aller plus loin ».

## Inventaire (prod, publiés, 2026-12-18)

13 modèles de 4e : 4-001 → `2da974f7`, `ace89247`, `4bee24f9` ; 4-002 → `995bd551`, `4d13f5d6`, `4b07cd65` ;
4-003 → `74a31e06`, `aa8d6e3b` (deux « signe d'un produit », aucun calcul d'enchaînement) ; 4-004 → `25c02016` ;
4-073 → `78feafed` ; 4-082 → `92be516e` ; 4-065 → `6c9c9649`, `c3db6174`. Sans point : `5d515eb1` (une seule
opération). 4-066 (`8b6f9e98`, `81ab97a2`) : chapitre 7. **Aucun Cours, aucune Méthode, aucun calcul
d'enchaînement avec des relatifs, aucun problème.** Aucun modèle de calcul n'a d'erreur prévue. Modèles de 5e
(sommes, différences, priorités) lus pour la Préparation ; aucun Cours de 5e (chapitres de 5e pas encore faits).

## Découpage et composition (validations 1 et 2, proposés le 2026-12-18)

Données : [`questions/series-4e-relatifs-composition.py`](../../wip/questions/series-4e-relatifs-composition.py).
Page unique : https://claude.ai/artifact/MD3LEKKYjCcebYJ3EmywEk (découpage et composition en tête, puis les 18
modèles publiés retenus).

| Partie                | Groupe                   | Notion                       | Types                                            |
| --------------------- | ------------------------ | ---------------------------- | ------------------------------------------------ |
| Multiplier et diviser | Multiplier               | produit                      | Cours · Méthodes · Démonstrations · Applications |
| Multiplier et diviser | Diviser                  | quotient                     | Cours · Applications                             |
| Multiplier et diviser | Somme de deux opposés    | sommes                       | Cours · Applications                             |
| Multiplier et diviser | Tester un signe          | instructions conditionnelles | Algorithmes                                      |
| Multiplier et diviser | —                        | Relatifs : calculs           | Bilan                                            |
| Enchaîner des calculs | Enchaîner des opérations | Relatifs : calculs           | Cours · Méthodes · Applications · Problèmes      |
| Enchaîner des calculs | Lire et écrire un calcul | écriture d'une expression    | Cours · Méthodes · Applications                  |
| Enchaîner des calculs | —                        | Nombres et calculs           | Bilan                                            |

20 séries (18 du bloc, 2 de Préparation), 97 questions et 2 cartes (`--total`). **14 modèles à écrire**
(`grades: ['4']`) : 2 cartes, 5 Cours, 3 Méthodes, 1 Démonstration, 1 Algorithme, 1 Application, 1 Problème.
Bilans : 13 et 11 questions, sans D1 ni Algorithmes.

### Questions posées à David

1. Démonstration D1 (« pourquoi (−3) × (−4) = 12 », étapes à ranger, par la distributivité) : la faire ?
   Recommandation : oui, c'est le seul raisonnement que le BO demande ici.
2. Préparation : deux séries de 5e (« Additionner et soustraire des relatifs », 6 q. ; « Priorités opératoires »,
   2 q.), `niveauxPreparation: ["5"]` ? Recommandation : oui.
3. Erreurs prévues des 5 modèles de 5e de la Préparation, dans le même lot ? Recommandation : oui.
4. `5d515eb1` (traduire une phrase à une seule opération, sans point) écarté ? Recommandation : oui.

### Réponse de David (2026-12-18)

« Oui », en réponse au message qui reprenait la page et les quatre recommandations : découpage et composition
validés ; **1. oui** (D1) ; **2. oui** (Préparation, deux séries, `niveauxPreparation: ["5"]`) ; **3. oui** (erreurs
prévues des 5 modèles de 5e dans le lot) ; **4. oui** (`5d515eb1` écarté).

## Lot des modèles : phase 0 (proposée le 2026-12-18)

14 modèles neufs, en brouillon, `grades: ['4']`, un point de 4e par modèle, rangés sur le nœud de leur point
(4-001 → « produit », 4-002 → « quotient », 4-082 → « sommes », 4-003 → « Relatifs : calculs », 4-004 et 4-073 →
« écriture d'une expression », 4-065 → « instructions conditionnelles » ; chaque point est sur ce nœud). Titres
distincts de la prod (vérifié). Question d'accès : personne ne lit rien de neuf (brouillons, visibles des seuls
admin et prof).

Formes : **Cours** = vrai/faux ou choix, et 2 cartes à retourner, chacune un modèle à part (`courseCard`, non
évaluable), `intent: "course"` ; **Méthodes** = choix **simple** de la démarche, sans calcul, `intent: "method"` ;
**Démonstration** = étapes à ranger, `intent: "proof"` ; **Algorithme** = choix, `intent: "algorithm"` ;
**Application, Problème** = case. Chaque variation a un coup de pouce et une correction (sans « 1. » en tête).

Énoncés ([enonces-redaction.md](../../pratiques/enonces-redaction.md)) : A1 en consigne d'exercice `Calcule.` et
l'énoncé ne garde que le calcul (`$$(-2) + 3 \times (-4) = ?$$`) ; P1 en phrase à trou (« La température est alors
de $?$ °C. ») ; les choix gardent leur question.

Erreurs prévues : 3 par case à nombre (jusqu'à 5), avec leur message, sur A1 et P1 ; aucune sur les cases choix ou
vrai/faux (le générateur les refuse : le piège de chaque option va dans la correction). Vérifiées par script sur
les tirages : aucune n'égale la bonne réponse, deux erreurs d'une même case ne coïncident pas.

**A. Multiplier · Cours** (4-001)

1. C1 « Carte : multiplier et diviser des relatifs » : même signe → positif, signes contraires → négatif, puis
   on multiplie (divise) les distances à zéro ; (−3) × 4 = −12 ; (−3) × (−4) = 12 ; (−12) ÷ 4 = −3 ; plusieurs
   facteurs non nuls : nombre pair de facteurs négatifs → positif, impair → négatif ; un facteur nul → produit nul.
2. C2 « Cours : signe d'un produit de relatifs, vrai ou faux », 4 var. : le produit de deux négatifs est négatif
   (faux) ; (−a) × b = a × (−b) (vrai) ; (−a) × (−b) × (−c) est positif (faux) ; (−1) × a est l'opposé de a (vrai). ×4

**B. Multiplier · Méthodes** (4-001)

1. M1 « Méthode : signe d'un produit de relatifs, par quoi commencer ? », 3 var. : signe de (−2) × 7 × (−5) ×
   (−1) × 3 → compter les facteurs négatifs (pièges : regarder le premier facteur ; calculer d'abord le produit ;
   compter tous les signes « − » du calcul) ; (−8) × 0 × (−3) → le produit est nul (piège : positif, deux facteurs
   négatifs) ; (−4) × (−6) → le signe d'abord, puis 4 × 6 (pièges : « moins par moins donne moins » ; additionner
   les signes). ×3

**C. Multiplier · Démonstrations** (4-001)

1. D1 « Démonstration : le produit de deux négatifs est positif », étapes à ranger, 2 var. (nombres tirés ; (−1) ×
   (−1)) : (−a) × b = −ab (un seul facteur négatif) ; (−a) × (b + (−b)) = (−a) × 0 = 0 ; par distributivité,
   (−a) × b + (−a) × (−b) = 0 ; (−a) × (−b) est donc l'opposé de −ab, soit ab. ×2

**D. Diviser · Cours** (4-002)

1. C3 « Cours : signe d'un quotient de relatifs, vrai ou faux », 3 var. : le quotient de deux négatifs est positif
   (vrai) ; (−20) ÷ 4 = 5 (faux) ; même règle des signes pour le produit et le quotient (vrai). ×3

**E. Somme de deux opposés · Cours** (4-082)

1. C4 « Cours : nombres opposés, vrai ou faux », 3 var. : −x + x = 0, x décimal tiré (vrai) ; l'opposé de −a est a
   (vrai) ; −a est toujours un nombre négatif (faux : si a est négatif, −a est positif). ×3

**F. Tester un signe · Algorithmes** (4-065)

1. AL1 « Condition qui teste le signe d'un produit », choix, 2 var. : le programme dit « négatif » quand nombre1 ×
   nombre2 est négatif → `nombre1 × nombre2 < 0` (pièges : `> 0`, `nombre1 < 0`, `nombre1 < 0 et nombre2 < 0`) ; il
   dit « positif » quand le quotient est positif → `nombre1 ÷ nombre2 > 0` (pièges symétriques). ×2

**G. Enchaîner des opérations · Cours** (4-003)

1. C5 « Carte : enchaîner des opérations avec des relatifs » : priorités inchangées (parenthèses, puis × et ÷,
   puis + et −) ; à priorité égale, de gauche à droite ; règle des signes à chaque opération ; (−2) + 3 × (−4) =
   (−2) + (−12) = −14 ; (−12) ÷ (−3) × 2 = 4 × 2 = 8.
2. C6 « Cours : priorités avec des relatifs, vrai ou faux », 4 var. : dans (−2) + 3 × (−4) on commence par
   (−2) + 3 (faux) ; (−8) ÷ 2 × (−2) = 2 (faux, 8) ; (−5 − 3) × 2 = −16 (vrai) ; 4 − (−3) × 2 = 14 (faux, 10) ;
   nombres tirés. ×4

**H. Enchaîner des opérations · Méthodes** (4-003)

1. M2 « Méthode : enchaînement de relatifs, par quoi commencer ? », 3 var. : 7 − 4 × (−3) → 4 × (−3) (pièges :
   7 − 4 ; le signe du résultat ; 7 × (−3)) ; (−6 + 2) × (−5) → la parenthèse ; (−24) ÷ 4 × (−2) → (−24) ÷ 4, de
   gauche à droite (piège : 4 × (−2) d'abord). ×3

**I. Enchaîner des opérations · Applications** (4-003)

1. A1 « Calculer un enchaînement d'opérations avec des relatifs », `Calcule.`, une case, 4 var. : a + b × c ;
   (a + b) × c ; a × b − c × d ; a ÷ b × c (quotients entiers), au moins un négatif dans chaque opération.
   Erreurs prévues : de gauche à droite sans priorité ((a + b) × c pour a + b × c, et l'inverse) ; signe d'un
   produit faux ; « − (−) » lu comme « − » ; à priorité égale, de droite à gauche (a ÷ (b × c)). ×4

**J. Enchaîner des opérations · Problèmes** (4-003)

1. P1 « Problèmes : températures et scores avec des relatifs », une case, 3 var. : la température baisse de b °C
   par heure pendant n heures depuis a °C (a − b × n < 0) ; QCM de N questions, +3 par bonne réponse, −2 par
   mauvaise, k bonnes (3k − 2(N − k), parfois négatif) ; moyenne de températures relevées (somme ÷ effectif, entière,
   négative). Erreurs prévues : (a − b) × n ; signe oublié (b × n − a) ; −2k au lieu de −2(N − k) ; somme non
   divisée ; un relevé négatif compté positif. ×3

**K. Lire et écrire un calcul · Cours** (4-004)

1. C7 « Cours : nommer un calcul, vrai ou faux », 3 var. : (a + b) × c est un produit (vrai) ; a + b × c est un
   produit (faux, c'est une somme) ; « le quotient de a par la somme de b et c » s'écrit a ÷ b + c (faux) ; nombres
   tirés. ×3

**L. Lire et écrire un calcul · Méthodes** (4-073)

1. M3 « Méthode : lire ou écrire un calcul, que chercher d'abord ? », 2 var. : nommer (a − b) ÷ c → chercher la
   dernière opération effectuée (pièges : la première de gauche à droite ; l'opération entre parenthèses ; le plus
   grand nombre) ; écrire « le produit de a par la différence de b et c » → des parenthèses autour de b − c (pièges :
   aucune parenthèse ; autour de a × b ; autour de a). ×2

**M. Publiés repris, erreurs prévues ajoutées** (`export-question-templates.ts` puis `update-published-questions.ts`
lancé par David ; seuls `expectedErrors` et les specs changent) :

- `2da974f7` « Calculer un produit », v0–v2 : signe oublié ; a + b (somme au lieu du produit) ; signe de la somme.
- `995bd551` « Diviser », v0–v2 : signe oublié ; produit a × b au lieu du quotient ; b ÷ a.
- `92be516e` « Somme de deux opposés », v0–v2 : −2x (v0) ; −x au lieu de x (v1) ; b + 2x, −b (v2).
- `78feafed` « Traduire une phrase… », v0–v3 : parenthèses oubliées ou mal placées ; ordre du quotient inversé.
- 5e (Préparation) : `32469cec` « Calculer une somme » (somme des distances à zéro avec le mauvais signe ; signe
  oublié), `1d41e370` « Soustraire » (− (−b) lu − b ; signe), `8c7942e4` « Simplifier l'écriture » (double signe mal
  simplifié), `b92b4b51` « Additionner plusieurs relatifs » (un terme compté du mauvais signe), `8e571049`
  « Enchaîner des opérations » (de gauche à droite sans priorité ; a − b + c pour a − (b + c)).
- Choix (`25c02016`, signes, conditions) : pas d'erreur prévue possible.

Bilans : chaque neuf évaluable hors D1 et AL1 y entre une fois au moins : partie 1 → C2, M1, C3, C4 ; partie 2 →
C6, M2, A1 (×2), P1 (×2), C7, M3.

### Réponse de David (2026-12-18)

« oui » : phase 0 validée.

## Journal

- 2026-12-18 : chapitre retrouvé, 7 points relevés, inventaire ; découpage et composition validés (« Oui »).
- 2026-12-18 : phase 0 validée (« oui »). Écart à la phase 0 : `8e571049` et `78feafed` reçoivent déjà leurs
  erreurs prévues dans la PR #4234 (`series-5e-priorites`) : retirés de ce lot, qui en complète 7.
- 2026-12-18 : lot écrit ([`questions/series-4e-relatifs.py`](../../wip/questions/series-4e-relatifs.py), dossier
  `scripts/questions/4e-series-relatifs/`) : 14 modèles, specs vertes, 0 avertissement ; erreurs prévues de A1 et
  P1 parcourues sur 8 613 tirages (conditions de tirage ajoutées là où deux erreurs ou une erreur et la réponse
  tombaient sur le même nombre). Simulation contre la prod : 14 à créer, 0 homonyme. Essai en base locale (copie) :
  14 brouillons créés, aperçu admin de A1, D1, AL1, P1 vu à 390 px, 0 erreur de console.
- 2026-12-18 : erreurs prévues des 7 publiés
  ([`questions/series-4e-relatifs-erreurs.py`](../../wip/questions/series-4e-relatifs-erreurs.py), lot `relatifs-erreurs-4`) :
  20 836 tirages parcourus, gardes `{{if}}` (doublon inerte) quand une erreur égalerait la réponse ou une autre
  erreur ; specs vertes ; contrôle : seuls `expectedErrors` et les specs ajoutées changent ; simulation
  d'`update-published-questions` : 7 cibles, toutes les specs vertes. 92be516e v0 et v1 : deux erreurs seulement
  (une troisième ne serait pas une erreur d'élève).
- 2026-12-18 : #4236 mergée (conflit sur `update-published-questions.ts` résolu en gardant les deux lots). Worktree
  de rangement ouvert. Création des brouillons et erreurs prévues des publiés demandées à David.
- 2026-12-18 : 14 brouillons créés en prod par David (C1 `d03efe8b` … M3 `036ab866`, ids dans les fichiers) ; erreurs
  prévues des 7 publiés écrites par David (`--publier`, 7 modifiés, vérifié : 22 cases avec erreurs). Migration de
  rangement : test vert avec (858), rouge sans (5 échecs), `security-auditor` sans finding bloquant ; #4245 mergée ;
  seule migration en attente ; `db:migrate` par David. Vérifié en prod : 14 rangés et tagués (4 produit/4-001,
  1 quotient/4-002, 5 « Relatifs : calculs »/4-003, 1 sommes/4-082, 1 conditions/4-065, 2 écriture/4-004 et 4-073).
  Relecture demandée.
- 2026-12-18 : relecture validée par David (« je valide ») ; `publier-lot` en simulation : 14 brouillons passent le
  contrôle. Publication demandée à David.
- 2026-12-18 : 14/14 publiés par David (`publier-lot --publier`, statut relu). Fichier des séries
  (`scripts/series/chapitres/4-relatifs.json`, générateur
  [`questions/series-4e-relatifs-fichier.py`](../../wip/questions/series-4e-relatifs-fichier.py)) : simulation 20 prêtes,
  0 refus ; essai local (modèle « Prévoir le signe 4e (essai) », chapitre dans « 6B West Bay ») : 20 enregistrées,
  rattachées, publiées, relance vide, page du prof vue, 0 erreur de console. `--publier` par David : 20 enregistrées,
  20 rattachées, 0 chapitre lié. Vérifié en prod : 20 rattachements, 18 typées avec notion et partie, 2 en
  Préparation. #4248 mergée. Chapitre clos.
