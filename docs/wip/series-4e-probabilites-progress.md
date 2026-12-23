# Chantier `series-4e-probabilites` — séries « Je vérifie que j'ai compris », probabilités (4e)

## Reprendre ici

_Mis à jour le 2026-12-23 : 26 modèles publiés, séries prêtes à créer en prod._

- **État** : 26 modèles publiés en prod ; fichier des 28 séries simulé contre la prod (0 refus) et essayé en base locale
  (28 enregistrées, relance sans écriture, page du chapitre vue)
- **Prochaine action** : après la commande de David, vérifier en prod 28 séries et 28 rattachements
  (`chapter_series.template_id`), commiter les ids du fichier, PR, merge, puis finir (skill § 6 : § 10 des pièges)
- **En attente de David** : `creer-series-chapitre.ts --fichier … --publier`, chemins absolus de ce worktree
- **Pièges en cours** : aucun
- **Worktree / branche** : `../ubumaths-wt-series-4e-probabilites-fichier`, `feat/series-4e-probabilites-fichier`

---

Skill `series-chapitre`, niveau `4`, chapitre 14 du journal d'année ([quatrieme-progress.md](quatrieme-progress.md)).

## Chapitre (prod, lecture seule, 2026-12-23)

- Modèle de chapitre **« Calculer ses chances : les probabilités »**, `6cd052a2-227c-4c42-8364-21a46925bd2b`. Chapitres
  de classe liés : **0**.
- 8 points reliés, aucun nœud archivé :

| Point        | Contenu                                                      | Nœud                                                 |
| ------------ | ------------------------------------------------------------ | ---------------------------------------------------- |
| 4-046, 4-047 | Univers, évènement ; contraire, réunion, intersection        | événements `bf76cfc3`                                |
| 4-048, 4-079 | Probabilité d'un évènement ; évènement contraire             | probabilité simple `a96ca5c4`                        |
| 4-049        | Deux épreuves                                                | Expériences aléatoires `ef42f135` (notion)           |
| 4-050, 4-051 | Distributions des fréquences, des probabilités ; fluctuation | fréquences `fee494e2`                                |
| 4-068        | Écrire un programme simple                                   | Variables et instructions `506c3771` (Algorithmique) |

- BO (`cycle-4/4-donnees.md`) : ni démonstration, ni prolongement.

## Inventaire (prod, publiés, 2026-12-23)

`question:specs` : tous verts. Aucun Cours ni Méthode de 4e.

| Modèle     | Var. | Point | Contenu                          | Sans erreur prévue (numéros depuis 0) |
| ---------- | ---- | ----- | -------------------------------- | ------------------------------------- |
| `4d716358` | 4    | 4-046 | Décrire une expérience aléatoire | v0, v1, v2                            |
| `abd1eeb7` | 5    | 4-047 | Contraire, réunion, intersection | v0, v3                                |
| `e73b947f` | 5    | 4-048 | Probabilité d'un évènement       | —                                     |
| `247fddd1` | 7    | 4-079 | Évènement contraire              | —                                     |
| `b28ed4fa` | 9    | 4-049 | Deux épreuves                    | —                                     |
| `bb4dc318` | 3    | 4-050 | Fréquences et probabilités       | —                                     |
| `17a469bb` | 3    | 4-051 | Fluctuation des fréquences       | — (choix)                             |

`f91149f2` et `81bacf03` (4-068) : rien d'aléatoire, non repris.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-23)

Données : [`questions/series-4e-probabilites-composition.py`](questions/series-4e-probabilites-composition.py) (`--total`).
Page unique : https://claude.ai/artifact/AyH2qLbw24QnpYiD2QC43H

| Partie                    | Groupe                           | Notion                    | Types                                       |
| ------------------------- | -------------------------------- | ------------------------- | ------------------------------------------- |
| Décrire le hasard         | Univers et évènements            | événements                | Cours · Applications                        |
| Décrire le hasard         | Contraire, réunion, intersection | événements                | Cours · Méthodes · Applications · Problèmes |
| Décrire le hasard         | —                                | événements                | Bilan                                       |
| Calculer une probabilité  | Probabilité d'un évènement       | probabilité simple        | Cours · Méthodes · Applications · Problèmes |
| Calculer une probabilité  | Évènement contraire              | probabilité simple        | Cours · Méthodes · Applications · Problèmes |
| Calculer une probabilité  | Deux épreuves                    | Expériences aléatoires    | Cours · Méthodes · Applications · Problèmes |
| Calculer une probabilité  | —                                | Expériences aléatoires    | Bilan                                       |
| Répéter l'expérience      | Fréquences et probabilités       | fréquences                | Cours · Méthodes · Applications             |
| Répéter l'expérience      | Fluctuation des fréquences       | fréquences                | Cours · Applications                        |
| Répéter l'expérience      | —                                | fréquences                | Bilan                                       |
| Programmer une simulation | Simuler avec un programme        | Variables et instructions | Algorithmes                                 |

27 séries du bloc et 1 de Préparation. 26 modèles à écrire : 7 cartes, 7 vrai/faux, 5 Méthodes, 2 Applications,
2 Problèmes, 3 Algorithmes.

### Questions posées à David

1. Quatre parties, un bilan pour chacune des trois premières ? Recommandation : oui.
2. Programmes Scratch à compléter, à lire et à ranger, sans attendre l'outil n° 125 ? Recommandation : oui.
3. Préparation « Le hasard en 5e » (3 cartes, 5 questions), `niveauxPreparation: ["5"]` ? Recommandation : oui.
4. Erreurs prévues de `4d716358` (v0 à v2) et `abd1eeb7` (v0, v3) dans le même lot ? Recommandation : oui.

### Réponse de David (2026-12-23)

« je valide » : découpage et composition validés tels que proposés sur la page, avec les quatre recommandations
(**1.** quatre parties, un bilan pour les trois premières ; **2.** programmes Scratch à compléter, à lire et à ranger,
sans attendre l'outil n° 125 ; **3.** Préparation « Le hasard en 5e », `niveauxPreparation: ["5"]` ; **4.** erreurs
prévues de `4d716358` v0 à v2 et `abd1eeb7` v0, v3 dans le lot).

## Lot des modèles : phase 0 (proposée et validée le 2026-12-23)

26 modèles neufs, en brouillon, `grades: ['4']`, un point de 4e par modèle, rangés sur le nœud de leur point (lu en
base, aucun archivé) : 4-046, 4-047 → « événements » `bf76cfc3` ; 4-048, 4-079 → « probabilité simple » `a96ca5c4` ;
4-049 → « Expériences aléatoires » `ef42f135` ; 4-050, 4-051 → « fréquences » `fee494e2` ; 4-068 → « Variables et
instructions » `506c3771`. Titres libres en prod (vérifiés). Question d'accès : personne ne lit rien de neuf
(brouillons, visibles des seuls admin et prof).

Formes : **Cours** = 7 cartes (`courseCard`, chacune un modèle à part, non évaluable) et 7 vrai/faux, `intent:
"course"` ; **Méthodes** = choix **simple** ou étapes à ranger, sans calcul, `intent: "method"` ; **Algorithmes** =
programmes Scratch affichés, `intent: "algorithm"`. Énoncés : phrases à trou, aucune consigne commune. Les cases choix,
vrai/faux et ranger n'ont pas d'erreur prévue (le piège de chaque option va dans la correction) ; chaque case à écrire
en a trois, vérifiées sur tous les tirages (aucune égale à la bonne réponse ni à une autre erreur de la case).

| Id   | Titre                                                       | Point | Variations                                                                                                                                                                  |
| ---- | ----------------------------------------------------------- | ----- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| C1   | Cours : l'univers et les évènements                         | 4-046 | carte : univers, issue, évènement entre accolades, évènement réalisé ; exemple du dé                                                                                        |
| C2   | Cours : vrai ou faux sur l'univers et les évènements        | 4-046 | 4 : ensemble d'issues (vrai) ; univers d'un dé = {6} (faux) ; on obtient 5, {4 ; 5 ; 6} réalisé (vrai) ; {3} pas un évènement (faux)                                        |
| A1   | Choisir l'univers d'une expérience                          | 4-046 | 3, choix : couleur d'une boule ; nombre de Pile avec deux pièces ; somme de deux dés                                                                                        |
| C3   | Cours : contraire, réunion, intersection                    | 4-047 | carte : contraire, A ∩ B, A ∪ B, ∅ ; exemple du dé, A pair, B multiple de 3                                                                                                 |
| C4   | Cours : vrai ou faux sur le contraire, « et », « ou »       | 4-047 | 4 : dé, A = {2 ; 4 ; 6}, B = {3 ; 6}, A ∪ B = {6} (faux) ; A et non A sans issue commune (vrai) ; A ∩ B = ∅, pas ensemble (vrai) ; issues communes écrites deux fois (faux) |
| M1   | Méthode : traduire une phrase avec ∩, ∪ ou la barre         | 4-047 | 3, choix : l'un au moins → A ∪ B ; les deux → A ∩ B ; A ne se réalise pas → non A                                                                                           |
| P1   | Problème : les dossards des joueurs                         | 4-047 | 3, un ensemble à écrire : gaucher ou capitaine ; gaucher mais pas capitaine ; ni gaucher ni capitaine                                                                       |
| C5   | Cours : la probabilité d'un évènement                       | 4-048 | carte : favorables ÷ total si les issues ont la même probabilité ; entre 0 et 1 ; P(∅) = 0 ; univers 1 ; somme des issues                                                   |
| C6   | Cours : vrai ou faux sur la probabilité d'un évènement      | 4-048 | 4 : impossible, 0 (vrai) ; P(A) = 1,2 (faux) ; deux issues, donc une chance sur deux (faux) ; somme 1 (vrai)                                                                |
| M2   | Méthode : favorables ÷ total, quand et comment ?            | 4-048 | 3, choix : dé équilibré → oui ; punaise → non ; lettres d'ALEATOIRE → 9 cartons                                                                                             |
| P2   | Problème : retrouver le contenu d'une urne                  | 4-048 | 3 : nombre de rouges ; nombre total de boules ; rouges à ajouter pour une probabilité de 1/2                                                                                |
| C7   | Cours : la probabilité de l'évènement contraire             | 4-079 | carte : P(non A) = 1 − P(A) ; ne pas obtenir 6, 5/6 ; « au moins un » ↔ « aucun »                                                                                           |
| C8   | Cours : vrai ou faux sur l'évènement contraire              | 4-079 | 4 : P(A) + P(non A) = 1 (vrai) ; contraire de « 6 », « 1 » (faux) ; « au moins un Pile » ↔ « aucun » (vrai) ; 0,3 et 0,3 (faux)                                             |
| M3   | Méthode : dire le contraire et s'en servir                  | 4-079 | 3, choix : ≥ k → < k ; trois boules toutes rouges → l'une au moins n'est pas rouge ; ne pas tirer le 7 parmi 50 → 1 − P(tirer le 7)                                         |
| C9   | Cours : une expérience à deux épreuves                      | 4-049 | carte : tableau ou arbre ; couple dans l'ordre ; pièce et dé, 2 × 6 = 12 issues                                                                                             |
| C10  | Cours : vrai ou faux sur deux épreuves                      | 4-049 | 4 : deux pièces, trois issues de même chance (faux) ; deux dés, 36 (vrai) ; somme 7 plus que 12 (vrai) ; 2 + 6 = 8 issues (faux)                                            |
| M4   | Méthode : organiser les issues de deux épreuves             | 4-049 | 3 : étapes à ranger, somme de deux dés ; choix : tableau pièce et dé → 2 lignes, 6 colonnes ; choix : urne avec remise → numéroter les boules                               |
| C11  | Cours : distribution des fréquences et des probabilités     | 4-050 | carte : l'une s'observe (effectif ÷ répétitions), l'autre se calcule ; deux diagrammes de même échelle                                                                      |
| C12  | Cours : vrai ou faux sur les fréquences et les probabilités | 4-050 | 4 : les fréquences changent, pas les probabilités (vrai) ; somme 1 (vrai) ; probabilité tirée des résultats (faux) ; 1 000 lancers, égales (faux)                           |
| M5   | Méthode : comparer des fréquences à des probabilités        | 4-050 | 2, choix : effectifs de 200 lancers → diviser chacun par 200 ; dé équilibré → comparer chaque barre à 1/6                                                                   |
| A2   | Comparer deux diagrammes : observé et calculé               | 4-050 | 3 : couleur au plus grand écart (choix) ; écart d'une couleur (case) ; diagramme qui ressemble le plus à la roue (choix)                                                    |
| C13  | Cours : la fluctuation des fréquences                       | 4-051 | carte : même série refaite, fréquences changées ; un écart ne prouve rien ; quatre séries de 50 lancers                                                                     |
| C14  | Cours : vrai ou faux sur la fluctuation des fréquences      | 4-051 | 4 : deux séries, toujours la même fréquence (faux) ; 0,46 prouve le truquage (faux) ; deux groupes différents (vrai) ; cinq Face, donc Pile (faux)                          |
| ALG1 | Scratch : compléter une simulation                          | 4-068 | 2, choix : condition « résultat > 4 » ; nombre aléatoire entre 1 et 8                                                                                                       |
| ALG2 | Scratch : prévoir le résultat d'une simulation              | 4-068 | 2, une case : 1 000 tirages de 1 à 10, « inférieur à s » : compteur attendu ; fréquence attendue                                                                            |
| ALG3 | Scratch : ranger les lignes d'une simulation                | 4-068 | 2, à ranger : 100 lancers d'une pièce, nombre de Pile ; 100 lancers d'un dé, nombre de 6                                                                                    |

Pièges des options : ceux de la composition (`questions/series-4e-probabilites-composition.py`).

**Écarts à la composition** (annoncés à David) :

- **M4**, étapes à ranger : « compter toutes les cases » et « compter celles qui conviennent » se permutent, un élève
  qui a raison serait refusé. Étapes : faire le tableau → écrire la somme dans chaque case → compter les cases qui
  conviennent → diviser ce nombre par 36.
- **A2** : le bloc `barres` refuse les fréquences décimales ; diagrammes **en pourcentages** (axe de 5 en 5), et v2
  demande le diagramme qui **ressemble le plus** aux probabilités (le hasard n'en exclut aucun).
- **C4** v0 : l'affirmation générale est vraie quand A = B ; remplacée par l'exemple du dé.

**Erreurs prévues des modèles neufs** :

| Modèle | Case                                                        | Erreurs prévues                                                                                |
| ------ | ----------------------------------------------------------- | ---------------------------------------------------------------------------------------------- |
| P1     | v0 gaucher ou capitaine (G ∪ C)                             | G ∩ C ; G seul ; C seul                                                                        |
| P1     | v1 gaucher mais pas capitaine                               | G entier ; G ∩ C ; capitaine mais pas gaucher                                                  |
| P1     | v2 ni gaucher ni capitaine (contraire de G ∪ C)             | G ∪ C ; contraire de G seul ; contraire de C seul                                              |
| P2     | v0 rouges parmi N, probabilité a/b (N ÷ b × a)              | N ÷ b, une seule part ; a, le numérateur ; N − rouges, les autres                              |
| P2     | v1 total, r rouges, probabilité a/b (r ÷ a × b)             | r × b, sans ÷ a ; b, le dénominateur ; total − r, les autres                                   |
| P2     | v2 rouges à ajouter, r rouges et n autres, r < n (n − r)    | n, le nombre final de rouges ; (n − r) ÷ 2, total resté fixe ; (n + r) ÷ 2, la moitié du total |
| A2     | v1 écart entre fréquence f et probabilité p, en % (positif) | f ; p ; f + p                                                                                  |
| ALG2   | v0 compteur attendu (100 × (s − 1))                         | 100 × s, s compris ; s − 1, les nombres favorables ; 1 000 − compteur, le contraire            |
| ALG2   | v1 fréquence attendue ((s − 1) ÷ 10)                        | s ÷ 10, s compris ; le compteur, sans diviser ; 1 − fréquence, le contraire                    |

Tirages restreints pour garder les erreurs distinctes, contrôlés par le script du générateur, notamment : P2 avec
a ≥ 2, b − a ≥ 2 et a ≠ b − a, v2 avec n + r pair et n ≠ 3r ; A2 avec f ≠ p, f ≠ 2p et p ≠ 2f ; ALG2 avec s ≠ 6. ALG2
dit « on s'attend à un compteur proche de ? » (la valeur donnée par la probabilité).

**Erreurs prévues des publiés de 4e** (`export-question-templates.ts`, puis `update-published-questions.ts` par David) :

| Modèle     | Var.                           | Erreurs prévues                                                                                            |
| ---------- | ------------------------------ | ---------------------------------------------------------------------------------------------------------- |
| `4d716358` | v0 univers (6, 8 ou 10 issues) | dernière issue oubliée ; 0 en trop ; {n}, le nombre de faces seul                                          |
| `4d716358` | v1 évènement, dé à six faces   | le contraire ; une issue oubliée (≥ 4 : le 4) ; une en trop (0 parmi les multiples, 3 dans « < 3 »…)       |
| `4d716358` | v2 évènement, dé à douze faces | le contraire ; une issue oubliée (le 2 premier ; 1 et 12 diviseurs) ; une en trop (1 premier, 0 multiple…) |
| `abd1eeb7` | v0 contraire de A              | A ; B ; le contraire de B                                                                                  |
| `abd1eeb7` | v3 A ∩ B vide                  | A ∪ B ; A ; B                                                                                              |

## Journal

- 2026-12-23 : chapitre retrouvé (8 points, 0 classe liée), inventaire, découpage et composition proposés.
- 2026-12-23 : découpage et composition validés par David (« je valide »), recommandations comprises.
- 2026-12-23 : phase 0 du lot proposée (26 neufs, 2 publiés à compléter) ; titres et nœuds vérifiés en prod.
- 2026-12-23 : phase 0 validée par David (« oui »), écarts M4, A2 et C4 compris.
- 2026-12-23 : lot écrit (`questions/series-4e-probabilites.py`, `questions/series-4e-probabilites-erreurs.py`), 142
  tirages contrôlés, simulation verte, toutes les variations vues à l'écran (énoncés, versos, corrections ; A2 et ALG1
  sur téléphone). Repris après l'écran : A2 v2 (diagrammes A, B, C dans l'énoncé, place tirée), M3 v0 (options entre
  guillemets entiers), ALG2 v1 (« en écriture décimale », comme Scratch l'affiche).
- 2026-12-23 : 26 brouillons créés et 2 publiés complétés en prod par David ; migration de rangement écrite (26 rangés,
  0 refus), `security-auditor` sans point bloquant.
- 2026-12-23 : PR #4489 mergée ; `db:migrate` (seule migration en attente) ; rangement vérifié en prod.
- 2026-12-23 : relecture validée par David (« je valide »), sans correction ; fichier des 28 séries généré.
- 2026-12-23 : 26 modèles publiés par David ; séries : simulation prod sans refus, essai local vert (4 modèles de 5e
  absents en local ôtés de la copie), page du chapitre vue côté prof.
