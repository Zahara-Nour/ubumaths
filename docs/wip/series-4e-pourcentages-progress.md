# Chantier `series-4e-pourcentages` — séries « Je vérifie que j'ai compris », pourcentages (4e)

## Reprendre ici

_Mis à jour le 2026-12-23 : relecture validée par David, fichier des 17 séries prêt sur la branche._

- **État** : 16 brouillons relus et validés (simulation de publication : 16 passent) ; fichier
  `scripts/series/chapitres/4-pourcentages.json` généré par `questions/series-4e-pourcentages-fichier.py` ; essai
  local bon (17 enregistrées, rattachées, publiées ; relance sans écriture ; page sans erreur de console) ; en prod la
  simulation ne refuse que les brouillons pas encore publiés
- **Prochaine action** : après les commandes de David, vérifier en prod (17 séries, 17 rattachements, notion et
  partie), commiter le fichier avec ses ids, PR, merge, puis clôture (skill § 6)
- **En attente de David** : `publier-lot.ts --dir scripts/questions/4e-series-pourcentages --publier`, puis
  `creer-series-chapitre.ts --fichier <worktree>/scripts/series/chapitres/4-pourcentages.json --publier`
- **Pièges** : le script écrit les ids dans le fichier du worktree : ne pas le régénérer après la publication
- **Worktree** : `ubumaths-wt-series-4e-pourcentages-fichier` (branche `feat/series-4e-pourcentages-fichier`)

---

Skill `series-chapitre`, niveau `4`, chapitre 13 du journal d'année ([quatrieme-progress.md](quatrieme-progress.md)).

## Chapitre (prod, lecture seule, 2026-12-22)

- Modèle de chapitre **« Faire évoluer une quantité : les pourcentages »**, `15d159d6-b864-4c51-a3ca-3b0a578f899d`,
  grades `4`, `draft`. Chapitres de classe liés : **0**. Aucune série.
- 4 points reliés : **4-056** (calculer avec des pourcentages), nœud « calculs de pourcentages » `a013145c`
  (Proportionnalité › Pourcentages) ; **4-057** (augmentation → coefficient), **4-080** (diminution → coefficient),
  **4-058** (définir le coefficient), nœud « variations en pourcentage » `4eb20dcf` (Proportionnalité › Évolutions).
  Aucun nœud archivé.
- Nœud commun : « Proportionnalité » seulement → deux parties, un bilan chacune.
- BO : automatismes « a % de c quand a vaut 100, 50, 25, 10, 1 » et « 20 % de 120 = … ; 30 = …/100 × 1 000 » ; ni
  démonstration, ni prolongement, aucun point de pensée informatique → ni Démonstrations, ni Algorithmes, ni « Pour
  aller plus loin ».

## Inventaire (prod, publiés, 2026-12-22)

Aucun brouillon sur les deux nœuds.

| Série visée                      | Publiés de 4e                                                           | Manque                                    |
| -------------------------------- | ----------------------------------------------------------------------- | ----------------------------------------- |
| Pourcentage d'une quantité       | `4f599434` v0, v1 ; `5c9f9111` (2, choix) ; `723c3b0b` (2, choix mult.) | Cours, Méthodes, taux décimaux, problèmes |
| Retrouver le taux ou la quantité | `4f599434` v2                                                           | Cours, Méthodes, le taux, problèmes       |
| Traduire une évolution           | `ccb51039` (8 var.), `76f5f143` (7 var.), `d727be44` v2                 | Cours, Méthodes                           |
| Calculer une évolution           | `ccb51039`, `76f5f143` v1, v3, v4 ; `d727be44` v0, v1                   | Méthodes, problèmes                       |

5e (Préparation) : cartes `ad17d4e6`, `60f64b55` ; `950cfa36`, `dfc918af`, `ade95ae4`, `ef08a256`, `5a6e1af9`.
3e (niveau suivant, non repris) : `e15a2da1` (carte), `2338ae38` (vrai/faux), `ea1ada2e` (méthode), `290dcf6f`, `24f7a007`.

`question:specs` (export dans le scratchpad) : toutes les specs vertes ; sans erreur prévue : `4f599434` v0, v2
seulement (le rapport dit « variation 1 (case 1) ; variation 3 (case 1) », numéros depuis 1). Choix des autres : sans objet.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-22)

Données : [`questions/series-4e-pourcentages-composition.py`](questions/series-4e-pourcentages-composition.py).
Page unique : https://claude.ai/artifact/Nr7w3TtUqPfhiWSZYA2Fys

| Partie                         | Groupe                           | Notion                    | Types                                       |
| ------------------------------ | -------------------------------- | ------------------------- | ------------------------------------------- |
| Calculer avec des pourcentages | Pourcentage d'une quantité       | calculs de pourcentages   | Cours · Méthodes · Applications · Problèmes |
| Calculer avec des pourcentages | Retrouver le taux ou la quantité | calculs de pourcentages   | Cours · Méthodes · Applications · Problèmes |
| Calculer avec des pourcentages | —                                | calculs de pourcentages   | Bilan                                       |
| Le coefficient multiplicateur  | Traduire une évolution           | variations en pourcentage | Cours · Méthodes · Applications             |
| Le coefficient multiplicateur  | Calculer une évolution           | variations en pourcentage | Méthodes · Applications · Problèmes         |
| Le coefficient multiplicateur  | —                                | variations en pourcentage | Bilan                                       |

17 séries (16 du bloc, 1 de Préparation), 86 questions et 5 cartes (`--total`). **16 modèles à écrire**
(`grades: ['4']`) : 3 cartes (C1, C3, C5), 3 Cours vrai/faux (C2, C4, C6), 4 Méthodes (M1 à M4), 3 Applications
(A1, A2, A3), 3 Problèmes (P1, P2, P3). Bilans : 12 et 9 questions.

### Questions posées à David

1. Deux parties (Calculer avec des pourcentages ; Le coefficient multiplicateur), deux groupes chacune, un bilan
   chacune ? Recommandation : oui.
2. Préparation « Appliquer un pourcentage en 5e » (2 cartes, 5 questions de 5e), `niveauxPreparation: ["5"]` ?
   Recommandation : oui.
3. Erreurs prévues de `4f599434` v0 et v2, dans le même lot ? Recommandation : oui.
4. Cours et Méthodes du coefficient multiplicateur écrits pour la 4e (C5, C6, M3, M4) plutôt que ceux de 3e ?
   Recommandation : oui.

### Réponse de David (2026-12-22)

« je valide » : découpage et composition validés tels que proposés sur la page, recommandations comprises (**1.** deux
parties, deux groupes et un bilan chacune ; **2.** Préparation de 5e, `niveauxPreparation: ["5"]` ; **3.** erreurs
prévues de `4f599434` v0 et v2 dans le lot ; **4.** Cours et Méthodes du coefficient multiplicateur écrits pour la 4e).

## Lot des modèles : phase 0 (proposée le 2026-12-22)

16 modèles neufs, en brouillon, `grades: ['4']`, un point de 4e par modèle, rangés sur le nœud de leur point (lu en
base) : 4-056 → « calculs de pourcentages » `a013145c` ; 4-057, 4-080, 4-058 → « variations en pourcentage »
`4eb20dcf`. Titres libres en prod (vérifiés). Question d'accès : personne ne lit rien de neuf (brouillons, visibles
des seuls admin et prof).

Formes : **Cours** = 3 cartes (`courseCard`, chacune un modèle à part, non évaluable) et 3 vrai/faux, `intent:
"course"` ; **Méthodes** = choix **simple** ou étapes à ranger, sans calcul, `intent: "method"`. Énoncés : phrases à
trou ; consigne commune seulement quand l'énoncé n'est qu'une formule (`Calcule.`) ; `$$…$$` seulement en fin de
phrase ; pourcentages écrits `t~\%`, unités en `\unit{}` ; nombres de moins de 10 000 et décimaux courts. Les cases
choix, vrai/faux et ranger n'ont pas d'erreur prévue (le piège de chaque option va dans la correction) ; chaque case
numérique en a trois, vérifiées sur tous les tirages (aucune égale à la bonne réponse ni à une autre erreur de la
case ; sinon gardée par un `{{if}}` qui la remplace par une autre vraie erreur).

| Id  | Titre                                                         | Point | Variations                                                                                                                           |
| --- | ------------------------------------------------------------- | ----- | ------------------------------------------------------------------------------------------------------------------------------------ |
| C1  | Cours : un pourcentage en écriture décimale                   | 4-056 | carte : t % = t/100 = 0,t ; 4,5 % = 0,045 ; 150 % = 1,5 ; t % de N = 0,t × N ; raccourcis 100, 50, 25, 10, 1 % ; t % de N = N % de t |
| C2  | Cours : vrai ou faux sur l'écriture décimale d'un pourcentage | 4-056 | 4 : 35 % de N = 0,35 × N (vrai) ; 5 % = 0,5 (faux) ; 150 % de 40 = 60 (vrai) ; 20 % de 50 = 50 % de 20 (vrai) ; valeurs tirées       |
| M1  | Méthode : le raccourci ou le décimal pour t %                 | 4-056 | 3, choix : 25 % de N → ÷ 4 ; 4,5 % de N → × 0,045 ; 75 % de N → le quart, puis × 3                                                   |
| A1  | Pourcentages à virgule, au-delà de 100 % et de tête           | 4-056 | 3 : t % de N (t = 2,5 ; 12,5 ; 4,5 ; 0,5) ; t % de N (t = 120, 150, 200, 250) ; a % de c (a = 100, 50, 25, 10, 1, automatisme)       |
| P1  | Problème : des pourcentages de la vie courante                | 4-056 | 3 : Ana 30 % de 60 €, Léo 60 % de 30 € (choix : Ana, Léo, autant) ; Go restants d'un forfait ; matières grasses d'un lait à 3,5 %    |
| C3  | Cours : retrouver un taux ou une quantité de départ           | 4-056 | carte : taux = part ÷ total, en % ; t % valent v → 1 % vaut v ÷ t, le nombre vaut v ÷ t × 100 ; 30 = 3/100 × 1 000                   |
| C4  | Cours : vrai ou faux sur le taux et la quantité de départ     | 4-056 | 4 : 15 sur 60 = 15 % (faux) ; 10 % valent 7 → 70 (vrai) ; 30 = 3/100 × 1 000 (vrai) ; 20 % valent 8 → 8 × 20 (faux)                  |
| M2  | Méthode : quel calcul pour le taux ou la quantité de départ ? | 4-056 | 3, choix : part et total → p ÷ N en % ; t % valent v → v ÷ t × 100 ; 7 élèves sur 25 → 7 ÷ 25 d'abord                                |
| A2  | Quel pourcentage d'une quantité ?                             | 4-056 | 2 : p est quel % de N ? ; c = ?/100 × N (automatisme)                                                                                |
| A3  | Retrouver une quantité dont on connaît un pourcentage         | 4-056 | 2 : t % d'un nombre valent v (t = 4, 15, 35, 40, 60, 75) ; n élèves, soit t % de la classe : effectif                                |
| P2  | Problème : retrouver un prix, un taux ou une capacité         | 4-056 | 3 : réduction de r €, soit t % du prix : prix avant ; sondage p sur N : taux ; réservoir à t % contient v L : capacité               |
| C5  | Cours : le coefficient multiplicateur                         | 4-058 | carte : arrivée ÷ départ ; + t % → × (1 + t/100) ; − t % → × (1 − t/100) ; > 1 hausse, < 1 baisse ; × 1,07 → + 7 %, × 0,65 → − 35 %  |
| C6  | Cours : vrai ou faux sur le coefficient multiplicateur        | 4-058 | 4 : + 20 % = × 1,2 (vrai) ; − 30 % = × 0,3 (faux) ; × 0,95 = − 5 % (vrai) ; de 50 € à 60 €, coefficient 10 (faux) ; valeurs tirées   |
| M3  | Méthode : du taux au coefficient et du coefficient au taux    | 4-057 | 3, choix : hausse de t % → 1 + t/100 ; hausse ou baisse → comparer k à 1 ; × 0,k → 1 − 0,k, en %                                     |
| M4  | Méthode : calculer une évolution avec le coefficient          | 4-080 | 2 : étapes à ranger d'une baisse de t % sur P ; choix : de a € à b €, le premier calcul → b ÷ a                                      |
| P3  | Problème : TVA, population, soldes et salaire                 | 4-057 | 4 : prix TTC (TVA 20 %) ; village + 2,5 % ; pull, − 20 % ou − 15 € (choix : A, B, autant) ; salaire + 3 %                            |

Pièges des options : ceux de la composition (`questions/series-4e-pourcentages-composition.py`).

**Erreurs prévues des modèles neufs** (cases numériques) :

| Modèle | Case                                 | Erreurs prévues                                                                    |
| ------ | ------------------------------------ | ---------------------------------------------------------------------------------- |
| A1     | v0 t % de N, t décimal (t × N ÷ 100) | t × N ÷ 10, virgule mal placée (4,5 % lu 0,45) ; t × N, sans ÷ 100 ; N − t         |
| A1     | v1 t % de N, t > 100 (t × N ÷ 100)   | (t − 100) × N ÷ 100, l'excédent seul ; t × N ; N + t                               |
| A1     | v2 a % de c (a × c ÷ 100)            | c × a ; c − a ; mauvais raccourci (÷ 10 pour 1 %, ÷ 100 pour 10 %, ÷ 4 pour 50 %…) |
| P1     | v1 Go restants (g × (100 − t) ÷ 100) | g × t ÷ 100, la part utilisée ; g − t ; g × (100 − t), sans ÷ 100                  |
| P1     | v2 matières grasses (3,5 × m ÷ 100)  | 0,35 × m ; 3,5 × m ; m − 3,5                                                       |
| A2     | v0 p est quel % de N (100 p ÷ N)     | 100 N ÷ p, quotient inversé ; p ÷ N, sans × 100 ; p recopié                        |
| A2     | v1 c = ?/100 × N (100 c ÷ N)         | 100 N ÷ c ; c ÷ N ; c × 100                                                        |
| A3     | v0 t % valent v (100 v ÷ t)          | v × t ÷ 100 ; v × t ; v × 100                                                      |
| A3     | v1 effectif (100 n ÷ t)              | n × t ÷ 100 ; n × t ; n × 100                                                      |
| P2     | v0 prix avant (100 r ÷ t)            | r × t ÷ 100 ; r + t ; 100 r ÷ t − r, le prix payé                                  |
| P2     | v1 taux du sondage (100 p ÷ N)       | 100 N ÷ p ; p ÷ N ; p                                                              |
| P2     | v2 capacité (100 v ÷ t)              | v × t ÷ 100 ; v × t ; v × (100 − t) ÷ t, ce qui manque                             |
| P3     | v0 prix TTC (1,2 x)                  | 0,2 x, la TVA seule ; x + 20 ; 0,8 x                                               |
| P3     | v1 population (1,025 n)              | 1,25 n ; n + 2,5 ; 0,025 n, l'augmentation seule                                   |
| P3     | v3 salaire (1,03 s)                  | 1,3 s ; s + 3 ; 0,03 s, l'augmentation seule                                       |

**Erreurs prévues du publié de 4e** (`export-question-templates.ts`, puis `update-published-questions.ts` par
David) :

| Modèle                            | Var. | Erreurs prévues             |
| --------------------------------- | ---- | --------------------------- |
| `4f599434` 1 % de c               | v0   | c ÷ 10 ; c ÷ 1 000 ; c − 1  |
| `4f599434` t % d'un nombre font v | v2   | v × t ÷ 100 ; v × t ; v ÷ t |

## Journal

- 2026-12-22 : chapitre retrouvé (4 points, 0 classe liée), inventaire, découpage et composition proposés (page à
  cocher). Journal d'année : chapitre 13 en cours.
- 2026-12-22 : composition validée par David (« je valide »), recommandations comprises. Phase 0 du lot proposée.
- 2026-12-22 : phase 0 validée par David (« oui »). Générateurs `questions/series-4e-pourcentages.py` (16 modèles) et
  `questions/series-4e-pourcentages-erreurs.py` (`4f599434` v0, v2 ; seuls `expectedErrors` et specs ajoutées changent,
  contrôlé par script) ; erreurs vérifiées sur tous les tirages. Écarts à la phase 0 : l'erreur « quotient inversé »
  (A2 v0 et v1, P2 v1) n'est gardée que si elle est décimale, sinon repli sur la différence ; `4f599434` v2 à t = 10 :
  v × t est la bonne réponse et v ÷ t égale v × t ÷ 100, replis v + t et v × 100 ; P2 v0 sans t = 40 (deux erreurs
  égales) ; P3 v1 : villages de moins de 1 000 habitants (pas d'espace des milliers). Specs : 16/16 et 1/1 fichiers
  verts, sans avertissement. Simulations : 16 à créer, 0 refus ; lot `pourcentages-erreurs-4`, 1 cible. Aperçus
  locaux de 11 modèles (choix, ranger, case dans une fraction, cartes) : rendu bon ; seule erreur de console, le
  script de mesure de Vercel refusé en local.
- 2026-12-22 : PR #4456 mergée. Worktree `series-4e-pourcentages-rangement` ouvert ; simulations : 16 à créer, 1 cible.
- 2026-12-22 : 16 brouillons créés en prod par David. Migration
  `20261222165723_questions_4e_series_pourcentages_rangement_tags` (16 rangés), test d'intégration
  `migrations-rangement-tags` vert.
- 2026-12-22 : PR #4458 mergée. `4f599434` complété en prod par David (relu conforme). `migration list --linked` : la
  migration de rangement est la seule en attente.
- 2026-12-22 : `db:migrate` par David ; rangement des 16 brouillons vérifié en prod (11 sur « calculs de
  pourcentages », 5 sur « variations en pourcentage », un point chacun). Relecture demandée.
- 2026-12-22 : P1 v0 « Ana et Léo » : réponse tirée (Ana, Léo, autant) au lieu de toujours « autant » (« oui » de
  David à la recommandation) ; la somme de Léo vaut a − 10, a + 10 ou a. Salaire de 1 400 à 1 900 € gardé. M1, C4, M2,
  A3, P2 et P1 v0 regardés à l'écran, toutes leurs variations : rendu bon. Une capture de P2 v0 sans ses nombres (prise
  avant le rendu des formules) : quatre reprises correctes, sous Safari et Chrome.
- 2026-12-23 : relecture des 16 brouillons validée par David. Fichier des séries généré (17 séries, 86 questions et 5
  cartes) ; essai local (modèle « Pourcentages 4e (essai) », 4 modèles de 5e absents en local ôtés de la copie) bon.
