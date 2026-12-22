# Chantier `series-4e-ratios` — séries « Je vérifie que j'ai compris », ratios et grandeurs quotients (4e)

## Reprendre ici

_Mis à jour le 2026-12-22 : chantier clos, journal archivé._

- **État** : clos. 19 modèles neufs publiés ; 5 publiés complétés (erreurs prévues) ; 18 séries écrites en prod et
  rattachées au modèle de chapitre (0 chapitre de classe lié pour l'instant), fichier `4-ratios.json` (#4434) ·
  **Prochaine action** : aucune · **En attente de David** : rien · **Worktree** : aucun.

---

Skill `series-chapitre`, niveau `4`, chapitre 12 du journal d'année ([quatrieme-progress.md](../../wip/quatrieme-progress.md)).

## Chapitre (prod, lecture seule, 2026-12-21)

- Modèle de chapitre **« Comparer par un rapport : ratios et grandeurs quotients »**,
  `526e6420-98d8-400d-9f8b-01b0e0ccb960`, grades `4`, `draft`. Chapitres de classe liés : **0**. Aucune série.
- 5 points reliés : **4-052** (grandeurs quotients), nœud « Vitesse » `f294eccf` (Proportionnalité › Vitesse) ;
  **4-053** (comparer par un rapport ou un ratio), **4-054** (égalités de rapports, ratio), **4-059** (partage
  proportionnel), nœud « ratio » `38228cd1` (Proportionnalité › Situations de proportionnalité › ratio) ; **4-055**
  (quatrième proportionnelle), nœud « quatrième proportionnelle » `4cb8e77b` (même parent).
- Nœud commun : « Proportionnalité » (racine du domaine) ; « ratio » et « quatrième proportionnelle » ont
  « Situations de proportionnalité » en commun.
- BO : ni démonstration, ni prolongement, aucun point de pensée informatique → ni Démonstrations, ni Algorithmes,
  ni « Pour aller plus loin ».

## Inventaire (prod, publiés, 2026-12-21)

| Série visée               | Publiés de 4e                                                       | Manque                                              |
| ------------------------- | ------------------------------------------------------------------- | --------------------------------------------------- |
| Grandeurs quotients       | `6b44d220` (1 var.), `1f44f932` (3), `1dd4d0ea` (6) ; 5e `ae994710` | Cours, Méthodes, durée h-min, km/h ↔ m/s, problèmes |
| Rapport et ratio          | `342cff76` (3)                                                      | Cours, Méthodes, écrire un ratio, problèmes         |
| Quatrième proportionnelle | `21c79ea0` (3), `44a3062b` (6)                                      | Cours, Méthodes, problèmes                          |
| Partage proportionnel     | `0c5f6039` (3)                                                      | Méthodes, partage à l'envers, problèmes             |

Sans erreur prévue (`question:specs`, numéros depuis 0) : `6b44d220` v0 ; `1dd4d0ea` v0–v5 ; `342cff76` v0, v1 ;
`21c79ea0` v0, v1 ; `0c5f6039` v0–v2. `1f44f932` et `44a3062b` en ont. Toutes les specs vertes. Aucun brouillon sur
les trois nœuds.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-21)

Données : [`questions/series-4e-ratios-composition.py`](../../wip/questions/series-4e-ratios-composition.py).
Page unique : https://claude.ai/artifact/MCneK2Ta4QsNF9U3KK9NR3

| Partie              | Groupe                    | Notion                         | Types                                       |
| ------------------- | ------------------------- | ------------------------------ | ------------------------------------------- |
| Grandeurs quotients | Grandeurs quotients       | Vitesse                        | Cours · Méthodes · Applications · Problèmes |
| Grandeurs quotients | —                         | Vitesse                        | Bilan                                       |
| Rapports et ratios  | Rapport et ratio          | ratio                          | Cours · Méthodes · Applications · Problèmes |
| Rapports et ratios  | Quatrième proportionnelle | Situations de proportionnalité | Cours · Méthodes · Applications · Problèmes |
| Rapports et ratios  | Partage proportionnel     | ratio                          | Méthodes · Applications · Problèmes         |
| Rapports et ratios  | —                         | Situations de proportionnalité | Bilan                                       |

18 séries (17 du bloc, 1 de Préparation), 94 questions et 6 cartes (`--total`). **19 modèles à écrire**
(`grades: ['4']`) : 3 cartes (C1, C3, C5), 3 Cours vrai/faux (C2, C4, C6), 5 Méthodes (M1 à M5), 4 Applications
(A1, A2, A3, A5), 4 Problèmes (P1, P3, P4, P5). Bilans : 11 et 14 questions.

### Questions posées à David

1. Deux parties (Grandeurs quotients ; Rapports et ratios), un bilan chacune ? Recommandation : oui.
2. Préparation « Coefficient, quotients et « par » en 5e » (3 cartes de 6e et 5e, 5 questions), `niveauxPreparation:
["5", "6"]`, et `ae994710` (5e) en Problèmes, `niveauxAcceptes: ["5"]` ? Recommandation : oui.
3. Erreurs prévues des cinq publiés de 4e repris qui n'en ont pas, dans le même lot ? Recommandation : oui.

### Réponse de David (2026-12-21)

« oui » : découpage et composition validés tels que proposés sur la page, recommandations comprises (**1.** deux
parties ; **2.** Préparation de 5e et 6e, `ae994710` en Problèmes ; **3.** erreurs prévues des cinq publiés de 4e
repris).

## Lot des modèles : phase 0 (proposée le 2026-12-21)

19 modèles neufs, en brouillon, `grades: ['4']`, un point de 4e par modèle, rangés sur le nœud de leur point (lu en
base) : 4-052 → « Vitesse » `f294eccf` ; 4-053, 4-054, 4-059 → « ratio » `38228cd1` ; 4-055 → « quatrième
proportionnelle » `4cb8e77b`. Titres libres en prod (vérifié). Question d'accès : personne ne lit rien de neuf
(brouillons, visibles des seuls admin et prof).

Formes : **Cours** = 3 cartes (`courseCard`, chacune un modèle à part, non évaluable) et 3 vrai/faux, `intent:
"course"` ; **Méthodes** = choix **simple** ou étapes à ranger, sans calcul, `intent: "method"`. Énoncés : phrases à
trou ; consigne commune seulement quand l'énoncé n'est qu'une formule (A2 : `Convertis.`, A3 v1 : `Simplifie.`) ;
`$$…$$` seulement en fin de phrase ; unités en `\unit{}` ; nombres de moins de 10 000. Les cases choix, vrai/faux et
ranger n'ont pas d'erreur prévue (le piège de chaque option va dans la correction) ; chaque case numérique en a
trois, vérifiées sur tous les tirages (aucune égale à la bonne réponse ni à une autre erreur de la case ; sinon gardée
par un `{{if}}`).

| Id  | Titre                                                                    | Point | Variations                                                                                                                                       |
| --- | ------------------------------------------------------------------------ | ----- | ------------------------------------------------------------------------------------------------------------------------------------------------ |
| C1  | Cours : les grandeurs quotients                                          | 4-052 | carte : quotient de deux grandeurs, unité lue « par » (km/h, km·h⁻¹), v = d ÷ t, d = v × t, t = d ÷ v, 1 h 30 min = 1,5 h, exemples              |
| C2  | Cours : vrai ou faux sur les grandeurs quotients                         | 4-052 | 4 : 80 km/h = 80 km en une heure (vrai) ; 1 h 30 = 1,30 h (faux) ; durée = distance × vitesse (faux) ; 1 m/s = 3,6 km/h (vrai)                   |
| M1  | Méthode : vitesse, distance ou durée, quel calcul ?                      | 4-052 | 4, choix : durée (d ÷ v) ; distance (v × t) ; 45 min d'abord en heures (0,75 h) ; m/s → km/h (× 3,6)                                             |
| M2  | Méthode : les étapes pour convertir des km/h en m/s                      | 4-052 | 1, étapes à ranger : v km en 1 h → v × 1 000 m en 1 h → 1 h = 3 600 s → v × 1 000 ÷ 3 600 m en 1 s                                               |
| A1  | Distance ou durée avec des heures et des minutes                         | 4-052 | 2 : distance parcourue en h h m min (m = 15, 30, 45) ; durée d'un trajet, en minutes                                                             |
| A2  | Convertir des km/h en m/s et des m/s en km/h                             | 4-052 | 2 : v km/h = ? m/s (v multiple de 18) ; w m/s = ? km/h                                                                                           |
| P1  | Problème : des grandeurs quotients de la vie courante                    | 4-052 | 4 : densité de population (choix) ; consommation aux 100 km ; durée de remplissage d'une piscine ; guépard en m/s contre voiture en km/h (choix) |
| C3  | Cours : rapport et ratio                                                 | 4-053 | carte : rapport a ÷ b, « k fois », ratio a : b, l'ordre compte, simplifier, 2 : 3 → 2/5 du total, ratio de trois nombres                         |
| C4  | Cours : vrai ou faux sur les ratios                                      | 4-053 | 4 : rapport de 12 à 4 = 3 (vrai) ; 2 : 3 = 3 : 2 (faux) ; 8 : 12 = 2 : 3 (vrai) ; filles 2 : 3 → 2/3 de la classe (faux)                         |
| M3  | Méthode : comparer, simplifier ou lire un ratio                          | 4-053 | 3, choix : comparer deux sirops (même quantité de sirop) ; simplifier (diviser les deux) ; part du total (a ÷ (a + b))                           |
| A3  | Écrire et simplifier un ratio                                            | 4-053 | 3 : ratio simplifié d'une situation (deux cases) ; simplifier a : b : c (trois cases) ; fraction du total                                        |
| P3  | Problème : un ratio dans une recette ou une maquette                     | 4-053 | 2 : lait pour f g de farine (ratio 2 : 5, 3 : 4, 2 : 3) ; longueur réelle, en m, d'une maquette au 1 : n                                         |
| C5  | Cours : égalités de rapports et produit en croix                         | 4-054 | carte : suites proportionnelles ⇔ rapports égaux ⇔ même ratio ; a ÷ b = c ÷ d ⇒ a × d = b × c ; quatrième proportionnelle b × c ÷ a              |
| C6  | Cours : vrai ou faux sur les égalités de rapports                        | 4-054 | 4 : produits en croix (vrai) ; 2, 3, 5 et 6, 9, 15 proportionnels (vrai) ; ajouter garde le rapport (faux) ; mauvaise diagonale (faux)           |
| M4  | Méthode : calculer une quatrième proportionnelle par le produit en croix | 4-055 | 3 : étapes à ranger ; choix de la bonne diagonale (b × c ÷ a) ; choix : quand le produit en croix sert (aucun coefficient simple)                |
| P4  | Problème : une quatrième proportionnelle en situation                    | 4-055 | 2 : carburant pour d' km ; change de dollars en euros (1 € = t $), arrondi au centime                                                            |
| M5  | Méthode : les étapes d'un partage proportionnel                          | 4-059 | 2 : étapes à ranger (parts, valeur d'une part, part de chacun) ; choix : la première part est les 2/5 de N                                       |
| A5  | Partage proportionnel à l'envers                                         | 4-059 | 2 : une part connue → l'autre part et le total (deux cases) ; écart connu → total                                                                |
| P5  | Problème : partager selon un ratio                                       | 4-059 | 2 : sable d'un béton 1 : 2 : 3 ; prime partagée selon les heures                                                                                 |

Pièges des options : ceux de la composition (`questions/series-4e-ratios-composition.py`).

**Erreurs prévues des modèles neufs** (cases numériques) :

| Modèle | Case                                    | Erreurs prévues                                                                       |
| ------ | --------------------------------------- | ------------------------------------------------------------------------------------- |
| A1     | v0 distance v × (h + m ÷ 60)            | v × (h + m ÷ 100), minutes lues comme centièmes ; v × h, minutes oubliées ; v ÷ durée |
| A1     | v1 durée en minutes (d ÷ v × 60)        | d ÷ v, en heures ; d ÷ v × 100 ; d × v                                                |
| A2     | v0 v km/h → m/s (v ÷ 3,6)               | v × 3,6 ; v × 1 000 ; v ÷ 60                                                          |
| A2     | v1 w m/s → km/h (w × 3,6)               | w × 60 ; w × 1 000 ; w × 3 600                                                        |
| P1     | v1 litres (c × d ÷ 100)                 | c × d ; c × d ÷ 10 ; c + d ÷ 100                                                      |
| P1     | v2 durée en heures (V ÷ q)              | V × q ; q ÷ V ; V ÷ q × 60                                                            |
| A3     | v0 deux cases du ratio                  | ordre inversé ; non simplifié ; simplifié à moitié (diviseur non maximal)             |
| A3     | v1 trois cases a : b : c                | non simplifié ; simplifié à moitié ; nombre d'une autre case                          |
| A3     | v2 fraction du total a ÷ (a + b)        | a ÷ b ; b ÷ (a + b) ; b ÷ a                                                           |
| P3     | v0 lait (f × b ÷ a)                     | f × a ÷ b, ratio inversé ; f + (b − a), écart ajouté ; f × b                          |
| P3     | v1 longueur réelle en m (ℓ × n ÷ 100)   | ℓ × n, en cm ; ℓ ÷ n ; ℓ × n ÷ 10                                                     |
| P4     | v0 litres (c × d' ÷ d)                  | d × d' ÷ c, mauvaise diagonale ; c + d' − d, écart ajouté ; c × d ÷ d'                |
| P4     | v1 euros (s ÷ t)                        | s × t ; s, non converti ; s × (2 − t), taux retiré comme un pourcentage               |
| A5     | v0 part de Tom (x × b ÷ a)              | x × a ÷ b ; x + (b − a) ; x × b                                                       |
| A5     | v0 total (x × (a + b) ÷ a)              | x × (a + b) ; x + b ; x + x × a ÷ b                                                   |
| A5     | v1 total (d × (a + b) ÷ (b − a))        | d × (a + b) ; d × (b − a) ; d × 2                                                     |
| P5     | v0 sable (m ÷ 3)                        | m ÷ 2 ; m × 2 ÷ 3 ; m ÷ 6                                                             |
| P5     | v1 part du premier (P × h₁ ÷ (h₁ + h₂)) | P ÷ 2, partage égal ; P × h₁ ÷ h₂ ; part de l'autre                                   |

**Erreurs prévues des publiés de 4e** (`export-question-templates.ts`, puis `update-published-questions.ts` par
David) :

| Modèle                                | Var. | Erreurs prévues                                                     |
| ------------------------------------- | ---- | ------------------------------------------------------------------- |
| `6b44d220` vitesse moyenne            | v0   | d × t ; t ÷ d ; d recopiée                                          |
| `1dd4d0ea` km/h → m/h                 | v0   | × 100 ; ÷ 1 000 ; recopié                                           |
| `1dd4d0ea` m/s → km/s                 | v2   | × 1 000 ; ÷ 100 ; recopié                                           |
| `1dd4d0ea` m/s → m/h                  | v3   | × 60 ; × 1 000 ; ÷ 3 600                                            |
| `342cff76` rapport f/g                | v0   | g/f, inversé ; f ÷ (f + g), part du total ; f − g, différence       |
| `342cff76` AB = ? × CD et CD = ? × AB | v1   | case 1 : 1/k ; a − c ; c ; case 2 : k ; c − a ; a                   |
| `21c79ea0` y                          | v0   | x + q − p, écart ajouté ; p × q ÷ x, mauvaise diagonale ; x recopié |
| `21c79ea0` c                          | v1   | a + r − p ; a × p ÷ r ; q × k, mauvais rapport                      |
| `0c5f6039` part d'Inès                | v0   | N ÷ 2, partage égal ; N × a ÷ b ; part de Tom                       |
| `0c5f6039` part à trois               | v1   | N ÷ 3 ; N ÷ n ; part d'un autre                                     |
| `0c5f6039` tombola                    | v2   | G ÷ 2 ; mise recopiée ; part de Noé                                 |

## Journal

- 2026-12-21 : chapitre retrouvé (5 points, 0 classe liée), inventaire, découpage et composition proposés (page à
  cocher). Journal d'année : chapitre 12 en cours.
- 2026-12-21 : composition validée par David (« oui »), recommandations comprises (**1.** deux parties ; **2.**
  Préparation de 5e et 6e, `ae994710` en Problèmes, `niveauxAcceptes: ["5"]` ; **3.** erreurs prévues des cinq publiés
  de 4e repris, dans le même lot). Phase 0 du lot proposée.
- 2026-12-21 : phase 0 validée par David (« oui »). Worktree `series-4e-ratios`. Générateurs `questions/series-4e-ratios.py`
  (19 modèles, erreurs vérifiées sur tous les tirages) et `questions/series-4e-ratios-erreurs.py` (5 publiés ; seuls
  `expectedErrors` et specs ajoutées changent, contrôlé par script). Écarts de tirage à la phase 0, sans changer les
  erreurs : A3 v1 écarte les tirages où deux erreurs tombent sur le même nombre ; A5 v1 prend b − a ≥ 3 (au lieu de 2,
  l'écart doublé égalait l'écart multiplié) ; P1 v0 parle de villages (populations < 1 000, sans espace des milliers
  sinon) ; P5 v1 prime < 1 000. Erreurs gardées par `{{if}}` (repli sur une autre vraie erreur) : `342cff76` v1
  (k = 2, c = k), `21c79ea0` v0 (q = p·k²) et v1, `0c5f6039` v1 (N ÷ 3 non décimal ou égal à une part) et v2.
  `1dd4d0ea` garde sans erreur ses variations 2, 5 et 6 (écartées des séries). Specs : 19/19 modèles verts, 5/5 publiés
  verts. Simulations : `create-questions` 19 à créer, 0 refus ; `update-published-questions --lot ratios-erreurs-4`
  5 cibles. Essai local : aperçus (choix tirés, ranger, tableau, 2 et 3 cases, carte) sans erreur de console.
- 2026-12-21 : PR #4422 mergée (conflit de la liste des lots résolu en gardant `equations-erreurs-5`). Worktree
  `series-4e-ratios-rangement` ouvert ; simulation `create-questions` : 19 à créer.
- 2026-12-21 : 19 brouillons créés en prod par David. Migration `20261221215958_questions_4_series_ratios_rangement_tags`
  (19 rangés), test d'intégration `migrations-rangement-tags` vert.
- 2026-12-22 : #4426 mergée ; `db:migrate` par David (part aussi `recherche_exercices_filtres` du chantier
  annales-bac, additive, session prévenue) ; rangement des 19 brouillons vérifié en prod (nœuds et points).
- 2026-12-22 : relecture validée par David ; `publier-lot --publier` : 19/19 publiés. Fichier des séries généré
  (`questions/series-4e-ratios-fichier.py`) : simulation 18 prêtes ; essai local (modèle « Ratios 4e (essai) », 6
  empruntés absents en local ôtés de la copie) : 18 enregistrées, rattachées, publiées, relance sans écriture, page du
  chapitre sans erreur de console. `--publier` en prod par David : 18 séries, 18 rattachements, 0 chapitre lié ; vérifié
  en prod (aucune série sans notion ni partie, Préparation dans sa section). PR #4434 mergée. Chantier clos.
