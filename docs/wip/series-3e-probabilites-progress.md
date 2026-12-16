# Chantier `series-3e-probabilites` — séries « Je vérifie que j'ai compris », Probabilités (3e)

## Reprendre ici

_Mis à jour le 2026-12-15 : PR de rangement mergée (#4174), `db:migrate` à lancer._

- **État** : 15 brouillons en prod ; 7 publiés complétés ; migration de rangement mergée (#4174), seule en attente
  en prod (`migration list --linked`) · **Prochaine action** : après `db:migrate`, vérifier le rangement en prod,
  relecture dans `/dev/modeles?noeud=3&statut=draft`, `publier-lot --publier` par David, puis fichier des séries
  (worktree `series-3e-probabilites-fichier`, générateur prêt) · **En attente de David** : relecture des 15 brouillons (migration appliquée)
  · **Pièges en cours** : aucun · **Worktree / branche** : aucun (rangement retiré au merge).

---

## Chapitre (prod, lecture seule, 2026-12-15)

- Modèle de chapitre **« Simuler pour prévoir : les probabilités »**, `6ea00eac-5232-417d-8c4e-86231fa6843c`, grades `3`,
  `draft`. Chapitres de classe liés : **0**. Aucune série.
- 4 points reliés :

| Point | Contenu                                                    | Nœud                                 | Notion (parent)                   |
| ----- | ---------------------------------------------------------- | ------------------------------------ | --------------------------------- |
| 3-033 | P(A ∪ B) + P(A ∩ B) = P(A) + P(B)                          | événements `bf76cfc3`                | Expériences aléatoires `ef42f135` |
| 3-034 | Simuler des expériences aléatoires indépendantes           | fréquences `fee494e2`                | Expériences aléatoires            |
| 3-035 | Stabilisation des fréquences, lien fréquence ↔ probabilité | fréquences `fee494e2`                | Expériences aléatoires            |
| 3-051 | Écrire un programme pour résoudre un problème              | Variables et instructions `506c3771` | Algorithmique (branche)           |

- BO (`cycle-4/3-donnees.md`) : prolongement « problème de l'erreur de D'Alembert ».

## Inventaire (prod, publiés, 2026-12-15)

`question:specs --template` sur chacun (tous verts ; variations depuis 0).

| Modèle     | Niv. | Var. | Point | Contenu                                      | Sans erreur prévue   |
| ---------- | ---- | ---- | ----- | -------------------------------------------- | -------------------- |
| `cd2ffd9b` | 3    | 7    | 3-033 | Relation P(A ∪ B), dans tous les sens        | v0 à v3              |
| `2c0bc696` | 3    | 4    | 3-033 | Tableau d'effectifs : et, ou, ou exclusif    | —                    |
| `bfb21166` | 3    | 4    | 3-033 | Jeux à deux épreuves                         | —                    |
| `c7928fc7` | 3    | 3    | 3-034 | Simuler deux épreuves (choix)                | — (choix)            |
| `302655b9` | 3    | 3    | 3-035 | Stabilisation des fréquences                 | v2                   |
| `6e99d291` | 3    | 5    | 3-051 | Programmes en blocs (chiffres, Syracuse…)    | — (rien d'aléatoire) |
| `d64ddd78` | 3    | 2    | 3-051 | Tortue (spirale, créneaux)                   | — (rien d'aléatoire) |
| `abd1eeb7` | 4    | 5    | 4-047 | Contraire, réunion, intersection (ensembles) | v0 à v3              |
| `b28ed4fa` | 4    | 9    | 4-049 | Deux épreuves                                | v0 à v3              |
| `e73b947f` | 4    | 5    | 4-048 | Probabilité d'un évènement                   | v0 à v3              |
| `247fddd1` | 4, 2 | 7    | 4-079 | Évènement contraire                          | v0 à v3              |
| `bb4dc318` | 4    | 3    | 4-050 | Fréquences et probabilités                   | v0                   |
| `17a469bb` | 4    | 3    | 4-051 | Fluctuation des fréquences (choix)           | —                    |
| `9507c1eb` | 6    | 1    | 6-187 | Carte : calculer une probabilité             | —                    |
| `ee4f1c09` | 6    | 1    | 6-188 | Carte : fréquence et probabilité             | —                    |

Aucun Cours ni Méthode de 3e. Aucun modèle de ces notions rangé sous un autre chapitre. Le bloc de programme à écrire
(`calcul`) n'a pas de nombre aléatoire : la simulation se fait en lisant et complétant des programmes Scratch.

## Découpage et composition (validations 1 et 2, proposées le 2026-12-15)

Données : [`questions/series-3e-probabilites-composition.py`](questions/series-3e-probabilites-composition.py).
Page unique : https://claude.ai/artifact/CnPm33ESjadEDRE7UA3nc8

| Partie                    | Groupe                             | Notion                    | Types                                       |
| ------------------------- | ---------------------------------- | ------------------------- | ------------------------------------------- |
| Réunion et intersection   | A ou B, A et B                     | événements                | Cours · Méthodes · Applications · Problèmes |
| Réunion et intersection   | —                                  | événements                | Bilan                                       |
| Fréquences et simulation  | Stabilisation des fréquences       | fréquences                | Cours · Méthodes · Applications             |
| Fréquences et simulation  | Simuler des épreuves indépendantes | fréquences                | Cours · Méthodes · Applications             |
| Fréquences et simulation  | —                                  | fréquences                | Bilan                                       |
| Programmer une simulation | Simuler avec un programme          | Variables et instructions | Algorithmes                                 |

13 séries du bloc + 2 de Préparation (« Calculer une probabilité », « Fréquence et probabilité », niveaux 4 et 6) :
73 items, dont 2 cartes de 6e (`--total` du script). **15 modèles à écrire** : C1–C6 (2 cartes), M1–M5, A1,
ALG1–ALG3. **7 publiés à compléter** (erreurs prévues) : voir `COMPLETER` dans le script.

### Questions posées à David

1. Trois parties et leurs groupes, rangements ci-dessus, Algorithmes sans bilan ? Recommandation : oui.
2. Algorithmes en programmes Scratch à lire et à compléter (le bloc `calcul` n'a pas de nombre aléatoire), et l'outil
   « nombre aléatoire » du bloc à écrire noté aux outils manquants ? Recommandation : oui.
3. Erreur de D'Alembert : pas de « Pour aller plus loin », `c7928fc7` v1 la porte déjà ? Recommandation : oui.
4. Préparation en deux séries, `niveauxPreparation` `["4", "6"]`, `niveauxAcceptes` `["4"]` (`abd1eeb7`, `b28ed4fa`
   dans le bloc), erreurs prévues des publiés repris dans le lot ? Recommandation : oui.

### Réponse de David (2026-12-15)

« je te suis », en réponse aux quatre recommandations : trois parties, rangements du tableau, Algorithmes sans bilan ;
programmes Scratch à lire et à compléter, outil « nombre aléatoire » du bloc `calcul` noté (n° 125 de
[outils-manquants.md](outils-manquants.md)) ; pas de « Pour aller plus loin » ; Préparation en deux séries,
`niveauxPreparation` `["4", "6"]`, `niveauxAcceptes` `["4"]`, erreurs prévues des publiés dans le lot.

## Lot des modèles : phase 0 (validée le 2026-12-15)

15 modèles neufs, en brouillon, `grades: ['3']`, un point de 3e par modèle, rangés sur le nœud de leur point (les quatre
points sont sur leur nœud : 3-033 → « événements », 3-034 et 3-035 → « fréquences », 3-051 → « Variables et
instructions »). Titres vérifiés absents de la prod. **Formes** : cartes (`courseCard`, chacune un modèle à part),
vrai/faux et choix simple en Cours ; Méthodes = choix **simple** sans calcul, ou étapes à ranger ; A1 et ALG2 = une
case ; ALG1, ALG3 = choix sous un programme Scratch (bloc `scratch`, « nombre aléatoire entre (1) et (6) » reconnu par
le dictionnaire français). Chaque variation a un coup de pouce. **Énoncés** (enonces-redaction.md) : phrase à trou
(« P(A ∪ B) = P(A) + P(B) − … ») ; consigne d'un problème dans l'énoncé, à l'impératif, avec un point ; aucune consigne
commune ne s'applique (pas de formule seule). **Erreurs prévues** : trois par case à écrire (A1, ALG2), vraies erreurs
d'élèves, avec leur message, vérifiées sur tous les tirages (aucune ne tombe sur la bonne réponse, deux erreurs d'une
case jamais égales) ; choix, vrai/faux et étapes n'en ont pas (outil n° 124) : le piège de chaque option va dans la
correction. **Question d'accès** : personne ne lit rien de neuf (brouillons, visibles des seuls admin et prof).

**A. A ou B, A et B · Cours** (3-033, « événements »)

1. C1 « Carte : réunion et intersection d'évènements » : A ∩ B (« A et B ») réalisé quand A et B le sont ; A ∪ B
   (« A ou B ») quand l'un au moins l'est ; P(A ∪ B) + P(A ∩ B) = P(A) + P(B) ; incompatibles : P(A ∪ B) = P(A) + P(B) ;
   exemple du dé à six faces (pair, multiple de 3 : 3/6 + 2/6 − 1/6 = 4/6).
2. C2 « Cours : vrai ou faux sur la réunion et l'intersection » : 4 var. (P(A ∪ B) = P(A) + P(B) toujours : faux ;
   incompatibles ⇒ P(A ∩ B) = 0 : vrai ; P(A ∪ B) ⩽ P(A) + P(B) : vrai ; A ∩ B réalisé dès que A l'est : faux). ×2
3. C3 « Cours : compléter la relation entre P(A ∪ B) et P(A ∩ B) » : choix simple, 2 var. (« P(A ∪ B) = P(A) + P(B) − … »
   → P(A ∩ B) ; « P(A ∩ B) = P(A) + P(B) − … » → P(A ∪ B) ; pièges : P(A) × P(B), 1, la même probabilité). ×1

**B. A ou B, A et B · Méthodes** (3-033)

1. M1 « Méthode : que calculer avec P(A ∪ B) + P(A ∩ B) = P(A) + P(B) ? » : choix simple, 3 var. (on connaît P(A), P(B),
   P(A ∩ B) → P(A ∪ B) ; on connaît P(A), P(B), P(A ∪ B) → P(A ∩ B) ; incompatibles, P(A) et P(B) → P(A ∪ B) par la
   somme ; pièges : « on ne peut rien calculer », « il manque P(A ∩ B) » quand A et B sont incompatibles,
   « P(A) × P(B) »). ×2
2. M2 « Méthode : compter les issues de « A ou B » dans un tableau » : choix simple, 2 var., tableau à double entrée
   (volière, classe) : les cases de la ligne A et de la colonne B, la case commune une seule fois (pièges : ligne +
   colonne, case commune comptée deux fois ; la case commune seule ; tout le tableau). ×1
3. M3 « Méthode : les étapes pour calculer P(A ∪ B) » : dé à douze faces, 4 étapes à ranger (écrire A et B ; écrire
   A ∩ B ; calculer P(A), P(B), P(A ∩ B) ; appliquer la relation). ×1

**C. Stabilisation des fréquences · Cours** (3-035, « fréquences »)

1. C4 « Carte : la stabilisation des fréquences » : fréquence = nombre de fois ÷ nombre de répétitions ; fluctue sur peu
   de répétitions ; se stabilise autour de la probabilité quand le nombre de répétitions augmente ; estimer une
   probabilité qu'on ne sait pas calculer (punaise) ; tableau 10 / 100 / 1 000 / 10 000 lancers (vertical, petit
   téléphone).
2. C5 « Cours : vrai ou faux sur la stabilisation des fréquences » : 4 var. (10 lancers d'une pièce donnent forcément
   5 Pile : faux ; plus on répète, plus la fréquence est en général proche de la probabilité : vrai ; la fréquence sur
   10 000 lancers est égale à la probabilité : faux ; on estime la probabilité qu'une punaise tombe pointe en haut en la
   lançant un grand nombre de fois : vrai). ×2

**D. Stabilisation des fréquences · Méthodes** (3-035)

1. M4 « Méthode : estimer une probabilité par une fréquence » : choix simple, 2 var. (punaise : la lancer un grand
   nombre de fois et calculer la fréquence ; pièges : deux lancers, « 1/2, il y a deux issues », « impossible » ; deux
   relevés, 20 et 2 000 lancers : le plus grand ; pièges : la fréquence la plus proche de 0,5, le premier, « les deux se
   valent »). ×2

**E. Stabilisation des fréquences · Applications** (3-035)

1. A1 « Se servir d'une probabilité estimée par une fréquence » : une case, 2 var. — v0 : sur N = 10 000 lancers, k fois
   pointe en haut (fréquence f au centième) ; sur n lancers (200 à 800), combien de fois environ ? (n × f, entier).
   Erreurs : k (l'effectif recopié) ; n ÷ 2 (« une chance sur deux ») ; n × (1 − f) (pointe en bas). v1 : dé truqué, le
   6 sorti k fois sur 10 000 ; estime P(6) (décimal). Erreurs : 1/6 (le dé équilibré) ; k ; f × 100 (pourcentage sans
   %). ×2

**F. Simuler des épreuves indépendantes · Cours** (3-034, « fréquences »)

1. C6 « Cours : vrai ou faux sur les épreuves indépendantes (3e) » : 4 var. (deux dés : le premier ne change rien au
   second : vrai ; deux tirages avec remise sont indépendants : vrai ; deux tirages sans remise sont indépendants :
   faux ; une simulation de 1 000 lancers donne la probabilité exacte : faux). ×2

**G. Simuler des épreuves indépendantes · Méthodes** (3-034)

1. M5 « Méthode : quel tirage au hasard pour simuler l'expérience ? » : choix simple, 3 var. (pièce → entier entre 1 et
   2 ; dé à six faces → entre 1 et 6, pièges : entre 0 et 6, entre 1 et 7 ; urne de 3 rouges et 2 vertes → entre 1 et 5,
   rouge de 1 à 3, pièges : entre 1 et 2, entre 1 et 3). ×2

**H. Simuler avec un programme · Algorithmes** (3-051, « Variables et instructions »)

1. ALG1 « Scratch : que simule ce programme ? » : choix simple sous un programme, 3 var. (« nombre aléatoire entre (1)
   et (6) » répété → un dé ; « entre (1) et (2) » → une pièce ; somme de deux « entre (1) et (6) » → la somme de deux
   dés ; pièges croisés et « un dé à douze faces » pour la somme). ×2
2. ALG2 « Scratch : la fréquence affichée par une simulation » : une case (fraction), 2 var. — v0 : le programme lance un
   dé 10 000 fois, compte les 6, dit compteur ÷ 10 000 : « de quelle probabilité ce nombre est-il proche ? » (1/6).
   Erreurs : 6 ; 1/2 (« sort ou ne sort pas ») ; 5/6 (le contraire). v1 : deux dés, compte les sommes égales à 7 (6/36,
   accepté 1/6). Erreurs : 1/11 (onze sommes possibles) ; 7/36 ; 1/36. ×2
3. ALG3 « Scratch : compléter une simulation de deux dés » : choix simple, 2 var. (la condition qui compte les sommes
   égales à 7 : « (a + b) = 7 », pièges : « a = 7 », « (nombre aléatoire entre (2) et (12)) = 7 » qui ne simule pas deux
   dés ; les doubles : « a = b », pièges : « a = 1 et b = 1 », « (a + b) = 2 »). ×2

**I. Modèles publiés à compléter** (`export-question-templates.ts`, puis `update-published-questions.ts` lancé par David)

Trois erreurs par case quand trois vraies erreurs existent, vérifiées sur tous les tirages :

1. `cd2ffd9b` v0 (P(A ∪ B)) : P(A) + P(B) sans retrancher ; + P(A ∩ B) ; P(A) + P(B) − 2 P(A ∩ B). v1 (P(A ∩ B)) :
   P(A) + P(B) ; P(A ∪ B) − P(A) ; P(A) × P(B). v2 (dé à douze faces) : (|A| + |B|) ÷ 12 ; |A ∩ B| ÷ 12 ; |A ∪ B| sans
   diviser. v3 (« ou » exclusif) : P(A ∪ B) ; P(A) + P(B) ; P(A ∩ B).
2. `abd1eeb7` v1, v2 (ensembles) : la réunion au lieu de l'intersection, et inversement ; A seul ; B seul.
3. `302655b9` v2 : k ; 1/2 ; k ÷ 1 000.
4. Préparation et Applications : `b28ed4fa` v0 à v3 (cases favorables sans diviser ; 1/2 ; 1 ÷ nombre de cases
   favorables) ; `e73b947f` v0 à v3 (favorables ÷ défavorables ; 1 ÷ favorables ; total ÷ favorables) ; `247fddd1`
   v0 à v3 (P(A) elle-même ; 1 + P(A) ; 100 − P(A) pour un décimal) ; `bb4dc318` v0 (l'effectif ; 1/6 ; effectif ÷ 100).

Bilans (composition validée) : C2, C3, M1, M2 (partie 1) ; C5, M4, A1, C6, M5 (partie 2), un exemplaire chacun.

## Journal

- 2026-12-15 : chapitre retrouvé (4 points), 18 modèles exportés et lus, `question:specs` sur chacun ; découpage et
  composition publiés sur une seule page.
- 2026-12-15 : découpage, composition et les 4 recommandations validés (« je te suis ») ; outil n° 125 noté ; phase 0
  du lot proposée.
- 2026-12-15 : phase 0 validée (« oui ») ; worktree ouvert. Lot écrit
  ([`questions/series-3e-probabilites.py`](questions/series-3e-probabilites.py),
  [`questions/series-3e-probabilites-publies.py`](questions/series-3e-probabilites-publies.py)) : `question:specs` vert
  sur les 22 fichiers ; erreurs prévues de A1 et des 7 publiés vérifiées sur tous les tirages ; contrôle par script :
  seuls `expectedErrors` et les specs ajoutées changent dans les publiés ; simulation `create-questions` (15 à créer,
  0 refus) et du lot `probabilites-erreurs-3` (7 à modifier, 122 specs neuves rouges sur le contenu actuel) ; rendu vu
  en local (aperçu admin : Scratch, tableau croisé, carte), 0 erreur de console.
- Écarts à la phase 0 : A1 v0 sans les m multiples de 5 (pour m = 25, j = 5, l'effectif 250 valait « une chance sur
  deux ») ; A1 v1 avec `acceptDecimal` (sinon 0,27 refusé en « mauvaise forme ») ; erreurs des publiés comme au § I,
  avec des gardes `{{if}}` : `cd2ffd9b` v1 (b = 2c), `e73b947f` v1 (m = n, n = 2m), `247fddd1` v2 (m = 1, m = n − 1)
  et v3 (r = v + b) ; troisièmes erreurs choisies autrement là où celles de la phase 0 tombaient sur la bonne réponse
  (`e73b947f` v0 : 1 ÷ total au lieu de 1 ÷ favorables ; `cd2ffd9b` v3 : « A sans B » au lieu de P(A ∩ B)).
- Pièges : le bloc `scratch` refuse « quand le drapeau vert est cliqué » (écrire « quand @greenFlag est cliqué ») et
  « si <…> alors » (écrire « si <> alors », case vide) ; le même « <…> » est dans `ee0bb30c`, publié au chapitre 12 :
  écart C70. Le juge réécrit `P(A)` en `P \left( A \right)` dans un message, sauf dans une formule qui contient ∩ ou ∪.
- 2026-12-15 : PR #4172 (lot) mergée ; worktree de rangement ouvert. Fichier des séries : générateur
  [`questions/series-3e-probabilites-fichier.py`](questions/series-3e-probabilites-fichier.py) (15 séries, 75 items : les
  73 de la composition et les 2 cartes neuves). Essai local (copie, ids locaux, sans les deux cartes de 6e absentes de
  la base locale) : chapitre « Probabilités (essai) » de la classe JADE lié au vrai modèle ; 15 séries enregistrées,
  rattachées, publiées ; relance vide ; page du prof vue (Préparation dans sa section, bloc par partie et groupe),
  0 erreur de console.
- 2026-12-15 : 15 brouillons créés en prod par David (ids dans les fichiers) ; `update-published-questions --lot
probabilites-erreurs-3 --publier` par David : 7 modifiés, relus conformes. Migration de rangement générée (15
  rangés : 3-033 ×6, 3-034 ×2, 3-035 ×4, 3-051 ×3) ; `migrations-rangement-tags.test.ts` vert avec (808 passés),
  rouge sans (5 échecs) ; `security-auditor` : aucun finding bloquant, personne ne gagne ni ne perd d'accès.
- 2026-12-15 : PR #4174 (rangement) mergée ; seule `20261215215228` en attente en prod.
- 2026-12-16 : migration appliquée par le `db:migrate` d’une autre session (celui de David : « up to date ») ; 15 rangés
  et tagués en prod. Relecture demandée à David.
- 2026-12-16 : relecture validée par David ; 15 modèles publiés (`publier-lot --publier`, David). Fichier des séries
  `scripts/series/chapitres/3-probabilites.json` : simulation prod propre, écrit par David (15 séries enregistrées et
  rattachées au modèle ; 0 chapitre de classe lié, donc 0 publication) ; vérifié en prod (15 rattachements, 2 en
  section « Préparation », aucune série typée sans notion ni partie).
