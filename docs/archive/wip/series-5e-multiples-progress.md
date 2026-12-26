# Chantier `series-5e-multiples` — séries « Je vérifie que j'ai compris », Multiples et diviseurs (5e)

## Reprendre ici

_Mis à jour le 2026-12-19, chantier clos._

- **État** : clos. 17 modèles publiés, 13 séries créées et rattachées au modèle de chapitre (0 chapitre de classe lié),
  2 cartes de Cours ajoutées aux Préparations de 2de (ch. 3) et de 3e (ch. 1) · **Prochaine action** : aucune ·
  **En attente de David** : rien · **Worktree / branche** : retirés au merge de la PR du fichier.

---

## Chapitre (prod, lecture seule, 2026-12-19)

- Modèle de chapitre **« Tester une division sans la poser : multiples et diviseurs »**,
  `b1e8fdbd-da42-4e04-a6d6-e32867ec9289`, grades `5`, `draft`, six sections dont « Préparation ». Chapitres de classe
  liés : **0**. Aucune série rattachée.
- 3 points reliés. Arbre (`curriculum_points.node_id`) : 5-009 → « multiples et diviseurs » ; 5-010, 5-119 →
  « critères de divisibilité » ; les deux sous « Divisibilité » (`0437884a`).
- BO : ni démonstration ni approfondissement ; « Mobiliser un algorithme dans le cadre du calcul numérique » (5-011,
  relié au ch. 1) ; prolongement historique et culturel : nombres premiers, crible d'Ératosthène. Automatismes du
  BO (critères par 2, 5, 10 ; division euclidienne ; 21 = 3 × 7) → Préparation et A1.

## Inventaire (prod, publiés, 2026-12-19)

Modèles publiés des nœuds de « Divisibilité », tous niveaux, et ceux de 6e et CM sur les multiples, exportés et lus
variation par variation (`question:specs --file`, 15/15 code 0, specs vertes).

| Nœud                     | 5e                                        | CM1, CM2, 6e (empruntables)                                                                       |
| ------------------------ | ----------------------------------------- | ------------------------------------------------------------------------------------------------- |
| multiples et diviseurs   | faf57d3b (3 var., choix)                  | CM1 5dbcc8dd, 6dbea912 ; CM2 9c69a637, d2be01f6, 2c8eb424, 84749b7b, 9adccef3, 71621ba5, 517dce40 |
| critères de divisibilité | e81493f7 (par 3), 9c03423a (par 9), choix | CM1 16056d25 (2), d6e49340 (5), 58cf29a1 (10)                                                     |
| division euclidienne     | —                                         | 6e c04b78f8, 7048083d, 0842eebd, 3c9284c5, 3f4bacc6, 595b954a, c98c7039                           |
| instructions condition.  | d01396e6 (Scratch, 5 var., point 5-011)   | —                                                                                                 |

**Aucun Cours ni Méthode de 5e.** 3e (f7d51551, 49a3d8ad, f4a88e1a) et 2de (5e7c28a2, d3657544, 6ca8d5f8, fa65910d,
943033bf, 5e6ce5a3, 73bceb97) : niveaux suivants, non empruntés.

**Erreurs prévues** : aucun modèle retenu n'en manque (choix, ou variations qui en ont : 84749b7b v0, c04b78f8 v0,
d01396e6 v2-v3 ; 84749b7b v1, seule sans erreur, est écartée).

## Découpage et composition (validations 1 et 2, proposés le 2026-12-19)

Données : [`questions/series-5e-multiples-composition.py`](../../wip/questions/series-5e-multiples-composition.py) (totaux par
script). Page à cocher : https://claude.ai/artifact/PyfSjhontnyGJmS2MmKaiN (capacité `db`).

| Partie                      | Groupes (rangement) · types                                                                                                                                                                                                                        | Séries | À écrire |
| --------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ | -------- |
| 1. Multiples et diviseurs   | Multiple, diviseur, divisible C M A · Lister des diviseurs et des multiples M A · Problèmes de multiples et de diviseurs P · Multiples et diviseurs avec un programme Alg (d01396e6 ×5) · Bilan (11) ; tous rangés sous « multiples et diviseurs » | 8      | 11       |
| 2. Critères de divisibilité | Critères de divisibilité par 3 et par 9 C M A · Bilan (7) ; rangés sous « critères de divisibilité »                                                                                                                                               | 4      | 6        |
| Préparation                 | Multiples, diviseurs et division euclidienne en CM et en 6e : 5dbcc8dd (v0), 6dbea912 (v0), 16056d25, d6e49340, 58cf29a1, c04b78f8 ×2 (v0)                                                                                                         | 1      | 0        |

12 séries typées + 1 de Préparation, **66 questions + 2 cartes** dans le bloc (compte du script) ; Préparation 7
questions. **17 modèles à écrire** (`grades: ['5']`) : 2 cartes, 2 vrai/faux, 6 Méthodes, 5 Applications, 2 Problèmes.
Chaque groupe a un nom de groupe. Empruntés dans le bloc : 7048083d v2 (6e), 9c69a637 v2, d2be01f6 v0, 2c8eb424,
84749b7b v0 et v2 (CM2).

### Questions posées à David

1. Découpage et composition : oui ? Recommandation : oui.
2. Préparation, `niveauxPreparation: ["6", "CM2", "CM1"]`, et `niveauxAcceptes: ["6", "CM2"]` pour les emprunts du
   bloc ? Recommandation : oui.
3. Nombres premiers, crible (prolongement historique et culturel du BO) : une série « Pour aller plus loin » ?
   Recommandation : non (ce n'est pas un approfondissement ; même choix que Brahmagupta au ch. 4).
4. Partie 2 sans Problèmes ? Recommandation : oui (un contexte n'ajoute rien au critère).

### Réponse de David (2026-12-19)

« je valide », en réponse au message qui reprenait la composition et les quatre recommandations : composition
validée ; **2. oui** (`niveauxPreparation: ["6", "CM2", "CM1"]`, `niveauxAcceptes: ["6", "CM2"]`) ; **3. non** (pas
de « Pour aller plus loin ») ; **4. oui** (partie 2 sans Problèmes).

## Lot des modèles : phase 0 (proposée le 2026-12-19)

17 modèles neufs, en brouillon, `grades: ['5']`, un point de 5e par modèle, rangement = nœud du point (vérifié en
prod : 5-009 sur « multiples et diviseurs » ; 5-010, 5-119 sur « critères de divisibilité »). Formes : **Cours** = 2
cartes (`courseCard`, chacune un modèle à part) et 2 vrai/faux ; **Méthodes** = choix **simple**, sans calcul, ou
étapes à ranger ; Applications et Problèmes à saisie, sauf A5 (choix multiple). Chaque variation a un coup de pouce.
Énoncés selon [enonces-redaction.md](../../pratiques/enonces-redaction.md) : phrase à trou, consigne commune en
`exerciseInstruction` (`Complète.`), `$$…$$` seule ou en fin de phrase. Entiers seulement ; aucune variable `e` ni `i`.
Titres grepés en prod le 2026-12-19 : « Cours : vrai ou faux sur les multiples et les diviseurs » est pris (2de), d'où
le titre de C2 ; les autres sont libres. Erreurs prévues : trois par case à saisie, parcourues par script sur tous les
tirages (aucune égale à la réponse ni à une autre de la case ; sinon garde `{{if}}`). Les choix n'en reçoivent pas :
le piège de chaque option va dans la correction. Question d'accès : personne ne lit rien de neuf (brouillons, visibles
des seuls admin et prof).

**A. Multiple, diviseur, divisible** (« multiples et diviseurs », 5-009)

1. C1 « Cours : multiple, diviseur, divisible », carte : si $a = b \times k$ (entiers), a est un multiple de b, b est
   un diviseur de a, b divise a, a est divisible par b ; c'est aussi « le reste de la division euclidienne de a par b
   est 0 » ; $42 = 6 \times 7$ ; 0 est multiple de tout nombre, 1 divise tout nombre.
2. C2 « Cours : vrai ou faux, multiple de ou diviseur de ? », 5 var. : « dire que 7 divise 35, c'est dire que 35 est
   divisible par 7 » (vrai) ; « 6 est un multiple de 18 » (faux, nombres tirés) ; « 0 est un multiple de 5 » (vrai) ;
   « tout entier a pour diviseurs 1 et lui-même » (vrai) ; « le reste de la division de N par d est r ≠ 0, donc d
   divise N » (faux, nombres tirés).
3. M1 « Méthode : savoir si un nombre en divise un autre », choix simple, 3 var. (N dans les tables ; N à trois
   chiffres ; d à deux chiffres) : chercher k tel que d × k = N, ou poser la division euclidienne et regarder si le
   reste est 0 ; pièges : N se termine-t-il par d, diviser d par N, N est-il pair.
4. M2 « Méthode : prouver qu'un nombre n'est pas un multiple », choix simple, 2 var. : l'encadrer entre deux
   multiples consécutifs ($7 \times 8 = 56 < 60 < 63 = 7 \times 9$), ou un reste non nul ; pièges : « pas dans la
   table jusqu'à 10 » (N > 10d), « N est pair », « N ne se termine pas par d ».
5. A1 « Écrire un multiple comme un produit », `Complète.`, $$N = d \times ?$$, 2 var. : N ≤ 100 (tables) ; N à
   trois chiffres, d de 11 à 25. Erreurs prévues : k − 1, k + 1 (multiple voisin), N − d (d ≥ 3, vérifié par
   script).
6. A2 « Le multiple juste avant, le multiple juste après », phrase à trou, 2 var. : « Le plus grand multiple de d
   inférieur à N est ? » ; « le plus petit multiple de d supérieur à N est ? » (N non multiple, ≤ 200). Erreurs
   prévues : N lui-même ; le multiple de l'autre côté ; N − d (v0) ou N + d (v1).

**B. Lister des diviseurs et des multiples** (« multiples et diviseurs », 5-009)

7. M3 « Méthode : les étapes pour écrire tous les diviseurs », 4 étapes à ranger (tester 1, 2, 3… dans l'ordre ; à
   chaque diviseur d, écrire la paire d × k = N ; s'arrêter quand d dépasse k ; écrire la liste dans l'ordre), 2 var.
   (36, 48).
8. M4 « Méthode : trouver un multiple commun », choix simple, 2 var. : écrire les multiples du plus grand jusqu'à en
   trouver un qui est multiple de l'autre ; pièges : additionner les deux nombres, chercher les diviseurs communs,
   prendre le plus grand des deux.
9. A3 « Combien de diviseurs ? », phrase à trou « N a ? diviseurs. », 3 var. : N ≤ 100 à 6, 8 ou 9 diviseurs (v2 :
   un carré, 36 ou 100). Erreurs prévues : D − 2 (1 et N oubliés), D − 1 (N oublié), D ÷ 2 (une seule fois chaque
   paire) ; v2 : D + 1 (la racine comptée deux fois) au lieu de D ÷ 2.

**C. Problèmes de multiples et de diviseurs** (« multiples et diviseurs », 5-009)

10. P1 « Problème : partager sans reste », 2 var. : N élèves en équipes de d (N multiple de d) → nombre d'équipes ; N
    chaises en rangées égales, au moins 2 rangées de 2 chaises → nombre de façons. Erreurs prévues : v0 → N × d,
    N − d, d ; v1 → D (1 et N comptés), D ÷ 2 (rangées × chaises et chaises × rangées confondues), D − 1.
11. P2 « Problème : quand se retrouvent-ils ? », 2 var. : deux bus partent ensemble toutes les a et b minutes (a,
    b ≤ 15, un diviseur commun > 1), dans combien de minutes repartent-ils ensemble ; le plus grand nombre de lots
    identiques avec x billes et y calots (≤ 30). Erreurs prévues : v0 → a × b, a + b, le plus grand des deux ; v1 → le
    plus petit des deux, x ÷ pgcd, y ÷ pgcd (billes ou calots par lot).

**D. Critères de divisibilité par 3 et par 9** (« critères de divisibilité »)

12. C3 « Cours : critères de divisibilité par 3 et par 9 », carte : par 2, 5, 10 (chiffre des unités) ; par 3 (somme
    des chiffres divisible par 3) ; par 9 (somme divisible par 9) ; 4 518 : 4 + 5 + 1 + 8 = 18. (5-010)
13. C4 « Cours : vrai ou faux sur les critères par 3 et par 9 », 4 var. : « divisible par 9 ⇒ divisible par 3 »
    (vrai) ; « divisible par 3 ⇒ divisible par 9 » (faux, contre-exemple tiré) ; « N se termine par 3, donc
    divisible par 3 » (faux, N tiré) ; « somme des chiffres 27 ⇒ divisible par 9 » (vrai). (5-119)
14. M5 « Méthode : quel critère de divisibilité regarder ? », choix simple, 3 var. (par 3, par 9, par 5) : la somme
    des chiffres (le chiffre des unités pour 5) ; pièges : le dernier chiffre, le premier chiffre, le nombre de
    chiffres. (5-010)
15. M6 « Méthode : les étapes du critère par 3 ou par 9 », 3 étapes à ranger (additionner les chiffres ; regarder si
    la somme est divisible, en recommençant si elle est grande ; conclure pour le nombre), 2 var. (par 3, par 9).
    (5-119)
16. A4 « Le chiffre manquant pour être divisible », phrase à trou, 2 var. : le chiffre caché de 4?8 pour être
    divisible par 9 (un seul, tirages sans le cas 0/9) ; le plus petit chiffre pour que 5?7 soit divisible par 3.
    Erreurs prévues : v0 → les deux chiffres qui donnent un multiple de 3 non multiple de 9, la somme des chiffres
    connus ; v1 → le deuxième plus petit chiffre (+3), le chiffre qui donne un multiple de 9 (s'il diffère), 0 (s'il
    ne convient pas, sinon garde). (5-119)
17. A5 « Par quels nombres est-il divisible ? », choix multiple parmi 2, 3, 5, 9, 10, 2 var. (divisible par 3 et pas
    par 9 ; par 9 et par 2), nombres de trois ou quatre chiffres tirés. (5-010)

### Réponse de David (2026-12-19)

« oui » : phase 0 validée telle quelle.

## Lot des modèles : écriture (2026-12-19)

- Générateur [`questions/series-5e-multiples.py`](../../wip/questions/series-5e-multiples.py) →
  `scripts/questions/5e-series-multiples/` : **17** modèles, `grades: ['5']`, brouillons, `intent` course/method (rien
  pour A1 à A5, P1, P2), rangement = nœud du point.
- Vérifié : 2 369 cases parcourues (toutes les saisies, tous les tirages) : aucune erreur égale à la réponse, aucune
  paire d'erreurs égales ; contrôles métier sur tous les tirages (nombre de diviseurs, chiffre caché unique ou plus
  petit, cases de A5, ppcm et pgcd de P2) ; `question:specs` 17/17 code 0, specs vertes, 0 avertissement ; simulation
  `create-questions` contre la prod : 17 à créer, 0 déjà en base.
- Essai local : lot créé dans la base LOCALE depuis une copie (scratchpad) ; page à cocher relue (énoncés,
  corrections, aucune accolade restante) ; aperçu admin (`pnpm voir --chrome`) de M3 (étapes à ranger), A4 (carré du
  chiffre caché) et A5 (cases à cocher) : rendu juste, 0 erreur de console.
- Ordres affichés (`ranger-attendus.ts`) : M3 `['3', '0', '1', '2']` ; M6 `['2', '0', '1']` (v0, v1).
- Écarts à la phase 0 : M3 en une variation qui tire 36 ou 48 (au lieu de deux variations identiques) ; A4 v1 : l'erreur
  « le chiffre qui donne un multiple de 9 » et « 0 » remplacées par c + 6 (le troisième chiffre qui convient), qui ne
  tombent jamais sur la réponse sans garde ; A2 : d tiré de 3 à 12 ; P2 v1 : y ≤ 30 et u, v différents de g (sinon
  « billes par lot » égalait la réponse).

## Rangement en prod (2026-12-19)

- PR du lot #4293 mergée (14:47 UTC). Worktree de rangement `series-5e-multiples-rangement`.
- `create-questions --publier` lancé par David : 17 brouillons créés, ids écrits dans les fichiers (branche de
  rangement).
- `migration-rangement.ts --nom 5_series_multiples` → `20261219154914_questions_5_series_multiples_rangement_tags.sql`
  - fixture : 17 rangés (11 « multiples et diviseurs », 5-009 ; 6 « critères de divisibilité », 5-010 et 5-119) ; test
    `migrations-rangement-tags` vert avec, **rouge sans** (5 échecs ; fichier écarté puis remis, à l'identique).
- `security-auditor` : aucun finding bloquant (même gabarit que la migration des relatifs, 17 ids seulement, gardes
  tout ou rien, rollback gardé). Question d'accès : personne ne lit rien de neuf, personne ne perd d'accès.
- #4297 mergée (16:02 UTC). `db push --dry-run` : notre migration et `20261219154814_questions_4_series_inverse` (session
  4e, prête d'après son journal). `db:migrate` lancé par David : les deux appliquées. Vérifié en prod : 17 brouillons
  rangés (multiples et diviseurs 11, tag 5-009 ; critères de divisibilité 6, tags 5-010 et 5-119). Seuls brouillons de
  5e en prod : les nôtres.

## Fichier des séries (2026-12-19)

- Relecture des 17 brouillons validée par David (« je valide », aucun avis en base) ; `publier-lot` en simulation : 17
  brouillons passent le contrôle.
- Générateur [`questions/series-5e-multiples-fichier.py`](../../wip/questions/series-5e-multiples-fichier.py) →
  `scripts/series/chapitres/5-multiples-et-diviseurs.json` : 13 séries (12 typées + Préparation), 75 items (66 questions
  - 2 cartes dans le bloc, 7 en Préparation) ; `niveauxAcceptes: ["6", "CM2"]`, `niveauxPreparation: ["6", "CM2",
"CM1"]`. Ids des 15 modèles repris et des 2 nœuds lus en prod (lecture seule) : tous publiés.
- Écart à la composition : Préparation, c04b78f8 ×2 sur v0 et **v1** (le schéma refuse une quantité plus grande que le
  nombre de variations retenues ; v1 « écris la bonne égalité » a ses erreurs prévues).
- Simulation contre la prod : 13 « à créer », 0 chapitre lié ; 31 refus, tous « pas publié (draft) » sur les 17
  brouillons (aucun refus de niveau ni de bilan).
- Essai local : copie du lot (ids locaux, publiés en SQL, base locale seulement) ; modèle « Multiples et diviseurs 5e
  (essai) » (`5e5e0000-…-0041`, prof local) lié à un chapitre de 6B West Bay (`…-0042`), Préparation du modèle `…-0043`
  (la « Préparation » par défaut du chapitre ôtée). 13 enregistrées, 13 rattachées, 13 publications ; relance : 0
  écrit. Capture prof (`pnpm voir --ordi --chrome`) : Préparation dans sa section, deux parties, groupes, bilans en fin
  de partie, 0 erreur de console.
- Publication du lot par David (`publier-lot --publier`, 17/17). Simulation du fichier : 13 séries prêtes, 0 refus.
  `creer-series-chapitre --publier` par David : 13 enregistrées, 13 rattachées ; vérifié en prod (13 séries distinctes,
  aucune série typée sans notion ni partie).

## Préparations des autres années (2026-12-19)

- Validé par David (« oui ») : les cartes `66a5e797` (multiple, diviseur, divisible) et `08b91440` (critères par 3 et
  par 9) en tête de « 2nde · Préparation · Multiples, diviseurs, critères de divisibilité » (`2-multiples-et-diviseurs.json`,
  aucun Cours du collège jusque-là) et de « 3e · Préparation · Multiples et diviseurs » (`3-fractions.json`). Simulation :
  « à compléter : + 2 modèle(s) » sur chacune, rien d'autre ; `--publier` par David : 1 complétée par fichier ; vérifié en
  prod (5 items, les deux cartes en tête).
