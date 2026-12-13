# Chantier `series-6e-operations` — séries « Je vérifie que j'ai compris », Opérations sur les décimaux (6e)

## Reprendre ici

_Mis à jour le 2026-12-13, fichier des séries prêt._

- **État** : 14 modèles publiés ; fichier des 20 séries prêt sur `feat/series-6e-operations-fichier` (simulation
  prod 0 refus, essai local vu) · **Prochaine action** : vérifier en prod (20 séries, rattachements, notions), commiter
  le fichier avec ses ids, PR, merge, cocher le chapitre dans `sixieme-progress.md`, archiver le journal · **En
  attente de David** : `creer-series-chapitre.ts --publier` sur le fichier du worktree (chemins absolus) · **Pièges
  en cours** : 0 chapitre de classe lié (aucune publication tant
  qu'une classe n'est pas liée) · **Worktree / branche** : `../ubumaths-wt-series-6e-operations-fichier` (`feat/series-6e-operations-fichier`).

---

## Chapitre (prod, lecture seule, 2026-12-13)

- Modèle de chapitre **« Prévoir avant de calculer : opérations sur les décimaux »**,
  `e4e551f6-c9a3-4b9c-97ac-cd47e321a602`, grades `6`, `draft`. Chapitres de classe liés : **0**. Aucune série
  rattachée. Nom court du niveau : « 6e ».
- 11 points reliés : 6-114, 6-198, 6-115, 6-116, 6-117, 6-118, 6-119, 6-120, 6-194, 6-195, 6-210.
- Arbre : 6-114 → « addition », 6-198 → « soustraction », 6-115, 6-117, 6-118, 6-120 → « multiplication » (sous
  « Décimaux : calculs ») ; 6-116 → « Décimaux : calculs » ; 6-119 → « arrondis et ordres de grandeur » (sous
  « Décimaux : numération ») ; 6-194, 6-195, 6-210 → « Préalgorithmique » (branche Algorithmique).
- BO : multiplication de deux décimaux en trois temps (aire et conversions ; décomposer, commutativité et
  associativité ; placer la virgule) et « recours systématique à un ordre de grandeur ». Ni démonstration ni
  approfondissement.

## Inventaire (prod, publiés, 2026-12-13)

43 modèles de 6e publiés sur les 11 points, tous lus variation par variation (export dans le scratchpad) ; aucun
brouillon. Plus, hors points du chapitre : 2aae946c et 60ad8893 (6e/5e, données inutiles), et les voisins de CM2
pour la Préparation. **Aucun Cours** (sauf e3d87166 v1, un « À savoir » à choix), **aucune Méthode** (sauf
51c8a618 et 5ae38a8a, « bien posée ? »).

| Point | Modèles publiés (id8)                                                                                                                      |
| ----- | ------------------------------------------------------------------------------------------------------------------------------------------ |
| 6-114 | b586bdf8, 6adcd053, 08bbf1c6, 0a93ac99, 85c1b573, e69cfdc9, 51c8a618                                                                       |
| 6-198 | 4b0b03b7, 6a16303a, 7d57fb3b, 01bdf786, 5ae38a8a, a2ba4759                                                                                 |
| 6-115 | e1b540fa, 44d352a2, 4a097db2, bac3e110, d3348c15, 7c1f54d2                                                                                 |
| 6-116 | e3d87166                                                                                                                                   |
| 6-117 | f5651c7d                                                                                                                                   |
| 6-118 | 9826af8b, 4b543657, 918598f5, ddbce820, 571ca739, 3c40e59b, 814a46a9, 33ff7000, 341cdac0, 04586513, e8db6091, 7607426e, 6268eb21, a29bf7c7 |
| 6-119 | 7deff4e0                                                                                                                                   |
| 6-120 | 7dcb0da1, 32b7a9bc                                                                                                                         |
| 6-194 | 4aa51892                                                                                                                                   |
| 6-195 | f1295102, 4cdf6959 (robot), 363058b7 (lutin)                                                                                               |
| 6-210 | befab91c                                                                                                                                   |

**Erreurs prévues** (`question:specs --file` sur l'export) : **35 des 48 modèles retenus** ont au moins une case
sans erreur prévue : 04586513 0a93ac99 0fad085e 32b7a9bc 341cdac0 3c40e59b 4643ed4a 4a097db2 4aa51892 4b0b03b7
4b543657 571ca739 6268eb21 6a16303a 6adcd053 7607426e 7c1f54d2 7d57fb3b 814a46a9 819df2a9 85c1b573 918598f5
9826af8b a2ba4759 b586bdf8 bac3e110 d3348c15 ddbce820 e1b540fa e3d87166 e8db6091 eca617ae f1295102 f5651c7d
ff3ee576. Sans case à saisie (rien à recevoir) : e69cfdc9, 01bdf786, a29bf7c7, 34bfa4b1 (opérations posées),
befab91c (programme), 51c8a618, 5ae38a8a (choix).

## Découpage et composition (validations 1 et 2, proposés le 2026-12-13)

Données : [`questions/series-6e-operations-composition.py`](questions/series-6e-operations-composition.py) (séries,
modèles × quantité, variations retenues, à écrire, notes, écartés). Page à cocher par série :
https://claude.ai/artifact/JHe3rarEwknT8qyYSXXWCt (capacité `db`).

| Partie                       | Groupes (rangement) · types                                                                                                                                                                    | Séries | À écrire |
| ---------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ | -------- |
| 1. Additionner et soustraire | Additionner et soustraire (Décimaux : calculs) C M A · Bilan (12)                                                                                                                              | 4      | 4        |
| 2. Multiplier                | Multiplier par 0,1 ; 0,01 ; 0,001 (Décimaux : calculs) C M A · Produit de deux décimaux (multiplication) C M A · Calculer astucieusement (multiplication) M A · Bilan (16, Décimaux : calculs) | 9      | 7        |
| 3. Contrôler et résoudre     | Ordres de grandeur (arrondis et ordres de grandeur) M A · Résoudre des problèmes (multiplication) M P · Bilan (10, Nombres et calculs)                                                         | 5      | 3        |
| 4. Programmes de calcul      | Programmes de calcul (Préalgorithmique) Algorithmes, sans bilan                                                                                                                                | 1      | 0        |
| Préparation                  | Calculer avec les décimaux au CM2 : ff3ee576, eca617ae, 819df2a9 ×2, 34bfa4b1, 0fad085e, 4643ed4a                                                                                              | 1      | 0        |

20 séries, **14 modèles à écrire** (`grades: ['6']`) : 3 cartes (poser + et −, × 0,1…, produit de deux décimaux),
3 vrai/faux, 8 Méthodes (regrouper, compenser, × 0,01, étapes d'un produit, regrouper des facteurs, par quel
calcul contrôler, résultat vraisemblable ?, choisir l'opération). Écartés : robot et lutin (au ch. 6), 08bbf1c6
(doublon à 4 termes), voisins de CM2 hors Préparation.

### Questions posées à David

1. Découpage et composition : oui ? Recommandation : oui.
2. Partie 4 « Programmes de calcul » sans bilan, robot et lutin laissés au ch. 6 ? Recommandation : oui.
3. Préparation « Calculer avec les décimaux au CM2 », `niveauxPreparation: ["CM2"]` ? Recommandation : oui.
4. Erreurs prévues des 35 modèles repris : les compléter dans ce chantier, en phase 0 à part (comme au ch. 1) ?
   Recommandation : oui.

### Réponse de David (2026-12-13)

« je valide », en réponse au message qui reprenait la composition et les quatre recommandations : composition
validée ; **2. oui** (partie 4 sans bilan, robot et lutin au ch. 6) ; **3. oui** (Préparation, `niveauxPreparation:
["CM2"]`) ; **4. oui** (erreurs prévues des modèles repris dans ce chantier, phase 0 à part).

## Lot des modèles : phase 0 (proposée le 2026-12-13)

14 modèles neufs, en brouillon, `grades: ['6']`, un point de 6e par modèle. Formes : **Cours** = 3 cartes
(`courseCard`, chacune un modèle à part, non évaluable) et 3 vrai/faux ; **Méthodes** = choix **simple** de la
démarche, sans calcul, ou étapes à ranger. Chaque variation a un coup de pouce. Aucune case à saisie : pas d'erreur
prévue à écrire, les pièges sont les propositions fausses. Titres distincts des modèles de la prod. Question
d'accès : personne ne lit rien de neuf (brouillons, visibles des seuls admin et prof). Rangement = nœud du point :
6-114 → « addition » ; 6-198 → « soustraction » ; 6-115, 6-117, 6-118, 6-120 → « multiplication » ; 6-116 →
« Décimaux : calculs » ; 6-119 → « arrondis et ordres de grandeur ».

**A. Additionner et soustraire · Cours**

1. C1 Carte « Poser une addition ou une soustraction de décimaux » : virgules alignées, chiffres de même rang en
   colonne, zéros ajoutés à droite (15 = 15,0 ; 15,2 = 15,20), virgule du résultat sous les autres ; exemple
   12,7 + 3,85 = 16,55. (6-114)
2. C2 Vrai ou faux, 3 var. : « pour poser 12,7 + 3,85, on aligne les derniers chiffres » (faux) ; « pour calculer
   15 − 3,6, on peut écrire 15 sous la forme 15,0 » (vrai) ; « 4,5 + 2,8 = 6,13 » (faux, 7,3), nombres tirés. ×2
   (6-198)

**B. Additionner et soustraire · Méthodes**

1. M1 « Calculer 3,7 + 5,8 + 6,3 astucieusement : quels nombres regrouper d'abord ? » choix simple : ceux dont la
   somme est un entier (3,7 et 6,3) (pièges : les deux premiers ; les deux plus grands ; ceux qui ont le même
   chiffre des unités) ; 2 var. (3 et 4 termes), nombres tirés. ×1 (6-114)
2. M2 « Calculer 24,6 + 1,9 de tête : que faire ? » choix simple : ajouter 2 puis retirer 0,1 (pièges : ajouter 2
   puis ajouter 0,1 ; ajouter 1 puis ajouter 9 ; ajouter 2 puis retirer 1) ; 2 var. (+ 1,9 ; − 1,9 : retirer 2
   puis ajouter 0,1). ×2 (6-198)

**C. Multiplier par 0,1 ; 0,01 ; 0,001 · Cours**

1. C3 Carte « Multiplier par 0,1 ; 0,01 ; 0,001 » : c'est diviser par 10, 100, 1 000 ; chaque chiffre recule de 1,
   2, 3 rangs (tableau des rangs) ; 45,6 × 0,01 = 0,456 ; le résultat est plus petit. (6-116)
2. C4 Vrai ou faux, 3 var. : « multiplier par 0,1 rend un nombre plus grand » (faux) ; « 45 × 0,01 = 0,45 »
   (vrai) ; « 3,2 × 0,1 = 3,02 » (faux, 0,32), nombres tirés. ×2 (6-115)

**D. Multiplier par 0,1 ; 0,01 ; 0,001 · Méthodes**

1. M3 « Calculer 34,5 × 0,01 : que faire ? » choix simple : reculer chaque chiffre de 2 rangs, comme pour diviser
   par 100 (pièges : avancer chaque chiffre de 2 rangs ; écrire deux zéros à la fin ; écrire 0,01 devant le
   nombre) ; 2 var. (× 0,01 ; × 0,001). ×2 (6-115)

**E. Produit de deux décimaux · Cours**

1. C5 Carte « Multiplier deux nombres décimaux » : multiplier sans les virgules, puis le produit a autant de chiffres
   après la virgule que les deux facteurs ensemble ; on n'aligne pas les virgules ; 2,3 × 1,4 = 3,22, l'aire en m²
   d'un rectangle de 2,3 m sur 1,4 m. (6-118)
2. C6 Vrai ou faux, 4 var. : « un produit est toujours plus grand que ses facteurs » (faux : 8 × 0,5 = 4) ;
   « 0,2 × 0,3 = 0,6 » (faux, 0,06) ; « 2,5 × 4 = 4 × 2,5 » (vrai) ; « pour poser 3,2 × 1,5, on aligne les
   virgules » (faux), nombres tirés. ×3 (6-117)

**F. Produit de deux décimaux · Méthodes**

1. M4 « Calculer 2,4 × 1,35 » : 4 étapes à ranger (calculer 24 × 135 = 3 240 ; compter les chiffres après la
   virgule : 1 + 2 = 3 ; placer la virgule : 3,240 = 3,24 ; contrôler : 2 × 1 = 2, proche de 3,24), nombres tirés.
   ×1 (6-118)

**G. Calculer astucieusement · Méthodes**

1. M5 « Calculer 0,25 × 7,3 × 4 astucieusement : que faire d'abord ? » choix simple : regrouper 0,25 × 4 = 1
   (pièges : calculer de gauche à droite ; calculer 7,3 × 4 d'abord ; regrouper 0,25 × 7,3) ; 3 var.
   (0,5 × 2 = 1 ; 0,25 × 4 = 1 ; 2,5 × 4 = 10), facteur du milieu tiré. ×2 (6-118)

**H. Ordres de grandeur · Méthodes**

1. M6 « Pour contrôler 38,7 × 5,2, par quel calcul le remplacer ? » choix simple : 40 × 5 (pièges : 30 × 5 ;
   387 × 52 ; 38 × 5,2) ; 2 var. (un produit ; une somme 38,7 + 5,2 → 40 + 5), nombres tirés. ×1 (6-119)
2. M7 « Léo trouve 38,7 × 5,2 = 20,124. Que penser ? » choix simple : c'est faux, le produit est proche de 40 × 5 =
   200 (pièges : c'est juste, il y a 3 chiffres après la virgule ; c'est juste, les chiffres sont les bons ; on ne
   peut pas savoir sans poser) ; 2 var. (virgule mal placée → faux ; résultat juste → « vraisemblable »), nombres
   tirés. ×2 (6-119)

**I. Résoudre des problèmes · Méthodes**

1. M8 Choisir l'opération, 3 var. : « Le kilogramme de pommes coûte 2,40 €. Léa en achète 1,5 kg. Que
   calcule-t-on pour trouver le prix ? » choix simple : 2,40 × 1,5 (pièges : 2,40 + 1,5 ; 2,40 ÷ 1,5 ;
   2,40 − 1,5) ; aire d'un rectangle de 3,5 m sur 2,4 m ; prix de 0,8 L de jus à 2,5 € le litre (le facteur < 1
   piège « multiplier, c'est agrandir »), nombres tirés. ×2 (6-120)

Bilans : chaque neuf évaluable (cartes exclues) y entre une fois : partie 1 → C2, M1, M2 ; partie 2 → C4, M3, C6,
M4, M5 ; partie 3 → M6, M7, M8.

## Erreurs prévues des modèles publiés : phase 0 (proposée le 2026-12-13)

35 modèles repris, **80 cases** sans erreur prévue (toutes les variations du modèle, pas seulement celles des
séries). Chaque erreur a son message au tutoiement et sa spec `incorrect` ; une erreur qui tombe sur la bonne
réponse d'un tirage est ignorée par le juge. Une ou deux seulement là où il n'y en a pas trois de réelles (dit au
lot). Ensuite : export, `update-published-questions.ts` en simulation, lancé par David.

**Additionner, soustraire** (b586bdf8, 4b0b03b7, 7d57fb3b, 6a16303a, ff3ee576, eca617ae ; ex. 12,7 + 3,85 ;
15,2 − 3,47 ; 10 − 3,6 ; 5,3 − 2,7) : parties additionnées à part (12,7 + 3,85 → 15,92) ; nombres alignés à
droite (→ 5,12) ; retenue oubliée (16,45) ; soustraction : chiffre du bas moins chiffre du haut (5,3 − 2,7 →
3,4), retenue oubliée sur les unités (3,6), entier recopié (10 − 3,6 → 7,6).

**Regrouper, compenser** (0a93ac99, 6adcd053, 85c1b573, a2ba4759) : retenue du regroupement oubliée (3,7 + 6,3 écrit
9,10 au lieu de 10) ; compensation dans le mauvais sens (24,6 + 1,9 → 26,6 ; 24,6 −
1,9 → 22,6) ; ajout de 1 au lieu de 2 (25,5).

**× 0,1 ; 0,01 ; 0,001** (d3348c15, 7c1f54d2, bac3e110, 4a097db2, e1b540fa, e3d87166 v2-4 ; ex. 34,5 × 0,01) :
multiplié par 100 au lieu de divisé (3 450) ; un rang de trop ou de moins (0,0345 ; 3,45) ; e3d87166 v2-3
(compléter ÷ ? et × ?) : 10 au lieu de 100, 0,01 au lieu de 0,1. 819df2a9 (× 10, 100, 1 000, CM2) : zéro ajouté
derrière la virgule (3,4 × 10 → 3,40), un rang de trop ou de moins.

**Produit de deux décimaux** (814a46a9, 3c40e59b, ddbce820, 571ca739, 6268eb21, f5651c7d ; ex. 0,2 × 0,3 ;
7 × 0,4 ; 2,3 × 1,4) : virgule d'un facteur seul (0,6 ; 32,2) ; virgules oubliées (28 au lieu de 2,8) ; parties
multipliées à part (2,3 × 1,4 → 2,12) ; 571ca739 (produit déduit d'un produit connu) : un rang de trop ou de
moins ; f5651c7d (aire cm² → dm²) : cm² recopiés, ÷ 10 au lieu de ÷ 100.

**Calculer astucieusement** (9826af8b, 4b543657, 918598f5, 341cdac0, 04586513, e8db6091, 7607426e, 0fad085e,
4643ed4a) : × 0,5 → doublé (×2) ou ÷ 5 ; × 1,5 → a + 0,5 ou a + 1,5 ; × 2,5 → 2a + 0,5 ; × 5 → × 10 sans prendre
la moitié, ou la moitié sans × 10 ; produits groupés : un zéro de trop ou de moins (× 10 au lieu de × 100) ;
multiples de 10 : zéros comptés de travers.

**Problèmes** (32b7a9bc v1-3) : prix et masse additionnés ; virgule mal placée (un rang) ; v3 (10 kg et 100 g) :
× 10 et ÷ 10 inversés.

**Programmes** (4aa51892 v2, case « combien de fois » : n au lieu de n + 2, n + 1 ; f1295102 v1-3) : étapes faites
dans l'ordre inverse ; dernière étape oubliée ; v3 (÷ 2) : division oubliée.

### Question posée à David

Les deux phases 0 (14 modèles neufs ; erreurs prévues des 35 modèles repris) : oui ? Recommandation : oui.

### Réponse de David (2026-12-13)

« je valide » : les deux phases 0 validées telles quelles (14 modèles neufs ; erreurs prévues des 35 repris).

## Lot des modèles : écriture (2026-12-13)

- Worktree `../ubumaths-wt-series-6e-operations`, branche `feat/series-6e-operations` (poussée). Générateur
  `docs/wip/questions/series-6e-operations.py` → `scripts/questions/6e-series-operations/` : **14** modèles,
  `grades: ['6']`, brouillons, rangement = nœud du point.
- Vérifié : `question:specs` 14/14 importables, specs vertes, sans avertissement ; simulation contre la prod : 14 à
  créer, 0 déjà en base ; créés en base locale (copie dans le scratchpad) ; aperçu admin (`pnpm voir --compte admin
--chrome`) de M7, M4, C5 : virgules décimales, étapes à ranger lisibles, 0 erreur de console.
- Ordre affiché des étapes de M4 (`ranger-attendus.ts`) : `['3', '0', '1', '2']`.
- Corrigé en route : `\textcolor` hors `$` dans la correction de M7 ; tirage de M5 qui donnait 2,5 × 2,5 × 4.
- Erreurs prévues des 35 repris : en cours dans le worktree `../ubumaths-wt-series-6e-operations-erreurs`
  (branche `feat/series-6e-operations-erreurs`).

## Rangement en prod (2026-12-13)

- `create-questions --publier` lancé par David sur le worktree : 14 brouillons créés, ids écrits dans les fichiers.
- `migration-rangement.ts` → `20261213133132_questions_6e_series_operations_rangement_tags.sql` + fixture ; test
  `migrations-rangement-tags` vert avec, **rouge sans** (5 échecs ; fichier écarté puis remis depuis une copie,
  diff vide).
- `security-auditor` : aucun finding bloquant (un UPDATE de nœud et un INSERT de tags sur les 14 ids, gardes tout ou
  rien, statut et `updated_at` inchangés) ; question d'accès : personne ne lit de contenu neuf.
- #3998 mergée par `pr:merger` (worktree retiré). `list_migrations` en prod : seule `20261213133132` en attente.
- `pnpm db:migrate` lancé par David ; vérifié en prod : 14 brouillons, chacun sous son nœud avec son point.

## Erreurs prévues des modèles publiés : écriture (2026-12-13)

- Branche `feat/series-6e-operations-erreurs`, PR #3997 : générateur `docs/wip/questions/series-6e-operations-erreurs.py`,
  instantané `scripts/questions/6e-series-operations-publies/` → `scripts/questions/6e-series-operations-erreurs/`
  (35 modèles, **195** erreurs prévues, une spec `incorrect` avec message par erreur), lot `operations-erreurs-6`.
- Vérifié : `question:specs` 35/35 importables, plus aucun « aucune erreur prévue » hors cases à choix (e3d87166 v1,
  4aa51892 v1 et v3) ; message cassé exprès → spec rouge ; simulation : 35 cibles, seuls `variations` et `testSpecs`
  changent, specs neuves rouges sur la prod.
- Une ou deux erreurs seulement là où il n'y en a pas trois de réelles (liste dans le générateur). Coïncidence
  restante : 4aa51892, n = 3, deux erreurs donnent la même réponse (le premier message s'affiche).
- CI de #3997 : 5 tests d'outillage hors sujet (pr-merger, bilan-machine, series-chapitre) en dépassement de délai,
  job relancé, vert au second passage ; #3997 mergée. Simulation depuis `main` : 35 cibles, specs neuves rouges sur la prod.

## Erreurs prévues en prod (2026-12-13)

- David a lancé `update-published-questions.ts --lot operations-erreurs-6 --publier` : 35 modifiés, relus conformes.
- Vérifié en prod : 35 modèles toujours publiés, 93 cases, **222** erreurs prévues (195 ajoutées + 27 d'avant) ;
  3 cases sans erreur, les 3 cases à choix (e3d87166 v1, 4aa51892 v1 et v3).

## Publication (2026-12-13)

- David : « je valide » (relecture des 14 brouillons). `publier-lot.ts` en simulation : 14 passent le contrôle ;
  `garde-niveaux-tags.ts` : aucun niveau manquant. David a lancé `--publier` : 14/14 publiés (statut relu).

## Fichier des séries (2026-12-13)

- Worktree `../ubumaths-wt-series-6e-operations-fichier`, branche `feat/series-6e-operations-fichier` (poussée).
  Générateur `questions/series-6e-operations-fichier.py` (composition + ids des 48 existants lus en prod ; 14 neufs
  lus dans `scripts/questions/6e-series-operations/`) → `scripts/series/chapitres/6-operations-sur-les-decimaux.json` :
  19 séries + 1 de Préparation, 132 questions ; `niveauxAcceptes: []`, `niveauxPreparation: ["CM2"]`.
- Simulation contre la prod : 20 prêtes, 0 refus, 0 chapitre lié.
- Essai local (copie dans le scratchpad) : modèle « Opérations sur les décimaux 6e (essai) » `6de20000…0001` lié à un
  chapitre de la classe locale « NOELIE » (6e), section « Préparation » du modèle propagée par trigger ; 21 brouillons
  locaux publiés (SQL, base locale) ; 20 enregistrées, rattachées, publiées ; relance = 0 écriture ; `pnpm voir
--compte prof` : Préparation en tête, quatre parties, groupes, bilans en fin de partie, 0 erreur de console.

## Écriture en prod (2026-12-13)

- David a lancé `creer-series-chapitre.ts --publier` sur le fichier de la branche : 20 enregistrées, 20 rattachées,
  0 publication (0 chapitre lié) ; ids et `base` écrits dans le fichier.
- Vérifié en prod (lecture seule) : 20 `chapter_series` du modèle, 19 typées (type, partie, groupe sauf bilans, notion)
  dans l'ordre du bloc, la Préparation dans sa section, formes Flash-cards / Saisie / Contrôle blanc. PR #4004.

## Journal

- 2026-12-13 : chapitre retrouvé, 11 points, 48 modèles exportés et lus ; composition et page publiées.
- 2026-12-13 : composition validée par David ; phases 0 du lot et des erreurs prévues proposées.
- 2026-12-13 : phases 0 validées ; lot écrit (14 modèles), specs vertes, essayé en base locale ; branche poussée.
- 2026-12-13 : brouillons créés en prod par David ; migration de rangement, test rouge/vert, audit sans bloquant ; #3998 mergée.
- 2026-12-13 : erreurs prévues des 35 repris écrites (195), PR #3997 mergée ; `db:migrate` passé, rangement vérifié en prod.
- 2026-12-13 : erreurs prévues écrites en prod par David et vérifiées (35 modèles, 222 erreurs).
- 2026-12-13 : 14 modèles publiés par David ; fichier des séries généré, simulation prod 0 refus, essai local vu ; écriture en prod demandée à David.
