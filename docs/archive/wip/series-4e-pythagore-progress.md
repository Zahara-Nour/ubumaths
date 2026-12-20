# Chantier `series-4e-pythagore` — séries « Je vérifie que j'ai compris », Pythagore et racine carrée (4e)

## Reprendre ici

_Mis à jour le 2026-12-20 : chantier clos, 16 séries en prod, journal archivé._

- **État** : clos. 16 séries en prod (15 du bloc, 1 de Préparation), rattachées au modèle de chapitre (aucune classe
  liée) ; fichier `scripts/series/chapitres/4-pythagore.json` avec ses ids · **Prochaine action** : aucune ·
  **En attente de David** : compléter les Préparations de 3e (ch. 11, 12, 14) par les cartes C1 et C3 ? ·
  **Pièges** : aucun · **Worktree / branche** : aucun après le merge.

---

Skill `series-chapitre`, niveau `4`, chapitre 7 du journal d'année ([quatrieme-progress.md](../../wip/quatrieme-progress.md)).

## Chapitre (prod, lecture seule, 2026-12-19)

- Modèle de chapitre **« Calculer une longueur dans un triangle rectangle : le théorème de Pythagore »**,
  `a0cd90ae-b8a5-4e48-a7d7-28f68abcf815`, grades `4`, `draft`. Chapitres de classe liés : **0**. Aucune série.
- 6 points reliés : **4-019** (définition de la racine carrée) et **4-020** (encadrer), nœud « définition »
  `bb08fec7` (Nombres et calculs › Racines carrées : sens et écritures) ; **4-034** (théorème), nœud « calcul de
  longueurs » `8e87ba03` ; **4-072** (réciproque et contraposée) et **4-035** (logique), nœud « réciproque »
  `4d461e9a` (les deux sous Géométrie › Théorème de Pythagore `67a8665d`) ; **4-066** (instructions
  conditionnelles), nœud `195147df` (Algorithmique).
- Racine carrée et Pythagore n'ont aucun nœud commun (Nombres / Géométrie) : deux parties, un bilan chacune.
- BO : ni démonstration ni approfondissement (prolongements : √2 non décimal, repères historiques) ; automatisme
  « carrés de 0 à 12 » → Préparation.

## Inventaire (prod, publiés, 2026-12-19)

| Série visée                | Publiés de 4e                                                         | Manque                    |
| -------------------------- | --------------------------------------------------------------------- | ------------------------- |
| Racine carrée d'un nombre  | `99f5a54a` (1), `ce6c3465` (2), `4df558f0` (4), `ee4e4979` (8), 4-019 | Cours, Méthodes           |
| Encadrer une racine carrée | `207d451a` (3), 4-020                                                 | Méthodes                  |
| Calculer une longueur      | `22d947f4` (11 var., 4-034), `58f04074` (7 var., solides)             | Cours, Méthodes, contexte |
| Réciproque et contraposée  | `5e85f283` (3, 4-072), `03f891f6` (4, 4-035)                          | Cours, Méthodes, calcul   |
| Algorithmes                | `8b6f9e98` (5), `81ab97a2` (3), 4-066                                 | test de la réciproque     |

Sans erreur prévue (`question:specs`, numéros depuis 0) : `22d947f4` v1, v2, v5 ; `207d451a` v1 ; `4df558f0`
v0–v3 ; `8b6f9e98` v1–v3. Toutes les specs vertes. Écartés : `22d947f4` v9, v10 (racine simplifiée, hors 4e) ;
`58f04074` v5, v6 (cône, pyramide : ch. 15) ; `70449b92`, `a81d1cdc` (3e).

## Découpage et composition (validations 1 et 2, proposés le 2026-12-20)

Données : [`questions/series-4e-pythagore-composition.py`](../../wip/questions/series-4e-pythagore-composition.py).
Page unique : https://claude.ai/artifact/LC41LFXkQBbG6s7f4PUz1p

| Partie                | Groupe                               | Notion                       | Types                                       |
| --------------------- | ------------------------------------ | ---------------------------- | ------------------------------------------- |
| Racine carrée         | Racine carrée d'un nombre            | définition                   | Cours · Méthodes · Applications             |
| Racine carrée         | Encadrer une racine carrée           | définition                   | Méthodes · Applications                     |
| Racine carrée         | —                                    | définition                   | Bilan                                       |
| Théorème de Pythagore | Calculer une longueur avec Pythagore | calcul de longueurs          | Cours · Méthodes · Applications · Problèmes |
| Théorème de Pythagore | Réciproque et contraposée            | réciproque                   | Cours · Méthodes · Applications             |
| Théorème de Pythagore | Tester un triangle avec un programme | instructions conditionnelles | Algorithmes                                 |
| Théorème de Pythagore | —                                    | Théorème de Pythagore        | Bilan                                       |

16 séries (15 du bloc, 1 de Préparation), 94 questions et 5 cartes (`--total`). **13 modèles à écrire**
(`grades: ['4']`) : 3 cartes (C1, C3, C5), 3 Cours vrai/faux (C2, C4, C6), 4 Méthodes (M1 à M4), 1 Problèmes en
situation (P1), 1 Application « tester un triangle » (R1), 1 Algorithmes (A1, la réciproque en programme).
Bilans : 10 et 13 questions, sans la série Algorithmes.

### Questions posées à David

1. Préparation « Carrés, aire du carré et arrondis » (2 cartes de 6e, 5 questions de 5e et 6e),
   `niveauxPreparation: ["5", "6"]` ? Recommandation : oui.
2. Écarter `22d947f4` v9, v10 (racine simplifiée) et `58f04074` v5, v6 (cône, pyramide, ch. 15) ?
   Recommandation : oui.
3. Erreurs prévues des publiés repris qui n'en ont pas (`22d947f4` v1, v2, v5 ; `207d451a` v1 ; `4df558f0` v1, v2 ;
   `8b6f9e98` v1–v3), dans le même lot ? Recommandation : oui.
4. Deux parties (Racine carrée, puis Théorème de Pythagore), faute de nœud commun ? Recommandation : oui.

### Réponse de David (2026-12-20)

« je valide » : découpage et composition validés tels que proposés sur la page, recommandations comprises
(**1.** Préparation de 5e et 6e, **2.** variations écartées, **3.** erreurs prévues des publiés de 4e repris,
**4.** deux parties).

## Lot des modèles : phase 0 (proposée le 2026-12-20)

13 modèles neufs, en brouillon, `grades: ['4']`, un point de 4e par modèle, rangés sur le nœud de leur point (lu
en base : `bb08fec7` « définition », `8e87ba03` « calcul de longueurs », `4d461e9a` « réciproque », `195147df`
« instructions conditionnelles »). Titres libres en prod (vérifié). Question d'accès : personne ne lit rien de
neuf (brouillons, visibles des seuls admin et prof).

Formes : **Cours** = 3 cartes (`courseCard`, chacune un modèle à part, non évaluable) et 3 vrai/faux,
`intent: "course"` ; **Méthodes** = choix **simple**, sans calcul, `intent: "method"` ; **A1** `intent:
"algorithm"`. Énoncés : phrases à trou ; consigne commune seulement quand l'énoncé n'est qu'une formule (aucun cas
ici) ; `$$…$$` seulement en fin de phrase. Les cases choix et vrai/faux n'ont pas d'erreur prévue (le piège de chaque
option va dans la correction) ; chaque case numérique en a trois, vérifiées sur tous les tirages (aucune égale à
la bonne réponse ni à une autre erreur de la case).

| Id  | Titre                                                    | Point | Variations                                                                                                                         |
| --- | -------------------------------------------------------- | ----- | ---------------------------------------------------------------------------------------------------------------------------------- |
| C1  | Cours : la racine carrée d'un nombre (carte)             | 4-019 | carte : √a positif de carré a ; pas de √ d'un négatif ; (√a)² = a, √(a²) = a ; côté d'un carré d'aire a ; encadrer par les carrés  |
| C2  | Cours : vrai ou faux sur la racine carrée                | 4-019 | 4 : √(−a) n'existe pas (vrai) ; √(k²) = k ou −k (faux) ; √(2k) = k (faux) ; (√a)² = a (vrai)                                       |
| M1  | Méthode : calculer avec une racine carrée                | 4-019 | 3 : √((−k)²), carré d'abord ; existence : signe du nombre sous la racine ; côté d'un carré d'aire a : √a                           |
| M2  | Méthode : encadrer une racine carrée                     | 4-020 | 2 : chercher les carrés parfaits qui entourent n ; de m² < n < (m + 1)² conclure m < √n < m + 1                                    |
| C3  | Cours : le théorème de Pythagore (carte)                 | 4-034 | carte : hypoténuse ; BC² = AB² + AC² ; ajouter pour l'hypoténuse, soustraire pour un autre côté ; valeur exacte ou arrondie        |
| C4  | Cours : vrai ou faux sur le théorème de Pythagore        | 4-034 | 4 : hypoténuse opposée à l'angle droit (vrai) ; BC = AB + AC (faux) ; hypoténuse = plus long côté (vrai) ; tout triangle (faux)    |
| M3  | Méthode : quel calcul pour une longueur avec Pythagore ? | 4-034 | 3 : √(AB² + AC²) pour l'hypoténuse ; √(BC² − AB²) pour un autre côté ; repérer l'hypoténuse d'abord                                |
| P1  | Problème : Pythagore en situation                        | 4-034 | 3, arrondi au dixième : échelle contre un mur √(L² − d²) ; chemin en diagonale d'un terrain √(a² + b²) ; câble d'un mât √(h² + d²) |
| C5  | Cours : réciproque et contraposée de Pythagore (carte)   | 4-072 | carte : plus long côté ; égalité → rectangle ; inégalité → pas rectangle ; calculer séparément ; contraposée toujours vraie        |
| C6  | Cours : vrai ou faux sur la réciproque de Pythagore      | 4-072 | 3 : égalité → rectangle en A (vrai) ; inégalité mais peut-être rectangle (faux) ; angle droit opposé au plus long côté (vrai)      |
| M4  | Méthode : prouver qu'un triangle est rectangle ou non    | 4-072 | 3 : quoi comparer ; calculer une longueur → théorème ; prouver « pas rectangle » → contraposée                                     |
| R1  | Tester si un triangle est rectangle                      | 4-072 | 3 (entiers ; décimaux ; côtés dans le désordre) : case « carré du plus long côté », case « somme des deux autres », conclusion     |
| A1  | Programme qui teste un triangle rectangle                | 4-066 | 2, choix : ce que dit le programme pour trois longueurs ; la condition à écrire à la place de « ??? »                              |

Pièges des options : ceux de la composition (`questions/series-4e-pythagore-composition.py`).

**Erreurs prévues des modèles neufs** (cases numériques) :

| Modèle | Case                       | Erreurs prévues                                                                                                     |
| ------ | -------------------------- | ------------------------------------------------------------------------------------------------------------------- |
| P1     | la longueur (3 situations) | longueurs ajoutées ou soustraites sans carré ; carrés ajoutés au lieu de soustraits (ou l'inverse) ; racine oubliée |
| R1     | carré du plus long côté c² | 2c (carré pris pour le double) ; carré d'un autre côté ; c (carré oublié)                                           |
| R1     | somme a² + b²              | a + b ; 2a + 2b ; a² + b² + c² (les trois carrés)                                                                   |

**Erreurs prévues des publiés de 4e** (`export-question-templates.ts`, puis `update-published-questions.ts` par
David) :

| Modèle                     | Var. | Erreurs prévues                                                                         |
| -------------------------- | ---- | --------------------------------------------------------------------------------------- |
| `22d947f4` hypoténuse      | v1   | AB + AC ; AB² + AC² (racine oubliée) ; 2AB + 2AC (carré pris pour le double)            |
| `22d947f4` côté            | v2   | BC − AC ; BC² − AC² (racine oubliée) ; 2BC − 2AC (carré pris pour le double)            |
| `22d947f4` valeur exacte   | v5   | AB + AC ; AB² + AC² ; √(2AB + 2AC)                                                      |
| `207d451a` côté d'un carré | v1   | case 1 : n ÷ 2 arrondi ; m − 1 ; m + 1 — case 2 : n ÷ 2 arrondi + 1 ; m ; m + 2         |
| `4df558f0` √(a²)           | v1   | a² (racine oubliée) ; a² ÷ 2 (racine prise pour la moitié) ; 2a                         |
| `4df558f0` √((−a)²)        | v2   | −a ; a² ; a² ÷ 2                                                                        |
| `8b6f9e98` si … sinon      | v1   | mauvaise branche ; nombre saisi recopié ; les deux branches appliquées                  |
| `8b6f9e98` deux « si »     | v2   | second test fait sur le nombre saisi ; nombre saisi recopié ; les deux « si » sans test |
| `8b6f9e98` « Gagné ! »     | v3   | a − 1 ; a + 1 (deux seulement : aucune troisième erreur réelle)                         |

Une erreur qui tomberait sur la bonne réponse pour certains tirages (2a = a² pour a = 2) est gardée par un `{{if}}`
qui la remplace par une autre vraie erreur.

## Journal

- 2026-12-20 : chapitre retrouvé (6 points, 0 classe liée), inventaire, découpage et composition proposés (page à
  cocher). Journal d'année : chapitre 7 en cours.
- 2026-12-20 : composition validée (« je valide ») ; phase 0 du lot proposée (13 neufs, 4 publiés à compléter).
- 2026-12-20 : phase 0 validée (« oui »). Worktree `series-4e-pythagore` ; générateurs
  `questions/series-4e-pythagore.py` et `-erreurs.py` (sur la branche) ; 13 neufs (120 specs) et 4 publiés complétés
  (138 specs), 0 souci sur tous les tirages ; simulations prod : 13 à créer, 4 à modifier ; essai local : 13
  brouillons, 5 aperçus sans erreur de console. Écart à la phase 0 : `8b6f9e98` v2, « les deux si appliqués sans
  test » égale la bonne réponse sur tous les tirages (la condition `q != r` force les deux « si ») ; remplacée par
  « premier si oublié » (n + d), soumise à David. PR #4345.
- 2026-12-20 : David crée les 13 brouillons en prod et lance `update-published-questions --lot pythagore-erreurs-4
--publier` (4 modifiés, erreurs prévues vérifiées en prod) ; le remplacement de l'erreur de `8b6f9e98` v2 est pris
  comme accepté (commande lancée sans réponse écrite ; à reposer si David le conteste). Ids et migration de rangement
  ajoutés à #4345 ; merge suspendu par un `deploy:prod` en cours.
- 2026-12-20 : merge suspendu par un `deploy:prod`, puis conflit avec `main` dans la liste des lots de
  `update-published-questions.ts` (lot `parallelogrammes-erreurs-5` d'une autre session, les deux gardés) ; #4345
  mergée. `migration list --linked` : seule la nôtre en attente. `db:migrate` demandé à David.
- 2026-12-20 : `db:migrate` de David : « up to date », la migration avait été poussée par le `db:migrate` d'une autre
  session ; lue dans `schema_migrations`, 13 brouillons rangés avec leur point (vérifié). Relecture demandée.
- 2026-12-20 : relecture validée par David (« je valide la relecture »). Simulation `publier-lot.ts` en prod :
  13 brouillons passent le contrôle. `--publier` demandé à David.
- 2026-12-20 : `publier-lot --publier` de David : 13/13 publiés (statut relu). Worktree
  `series-4e-pythagore-fichier` ; générateur `questions/series-4e-pythagore-fichier.py` (ids et nœuds lus en prod) ;
  simulation prod : 16 séries prêtes, 0 chapitre lié. Essai local (modèle « Pythagore 4e (essai) », chapitre de
  6B West Bay, 13 neufs publiés en local) : 16 enregistrées, rattachées, publiées ; relance : rien d'écrit ;
  `pnpm voir --compte prof` : Préparation dans sa section, deux parties, groupes et bilans dans l'ordre, 0 erreur.
- 2026-12-20 : `creer-series-chapitre --publier` de David : 16 séries enregistrées, 16 rattachées au modèle,
  0 chapitre lié. Vérifié en prod (lecture seule) : 16 séries, 1 de Préparation dans sa section, 16 rattachements,
  aucune série typée sans notion ni partie. Ids commités. Journal d'année : chapitre 7 fait, ligne « Préparations à
  revoir » ajoutée. Les cartes C1 (racine carrée) et C3 (Pythagore) comblent trois lignes du journal de 3e
  (ch. 11, 12, 14) : proposé à David. Journal archivé.
