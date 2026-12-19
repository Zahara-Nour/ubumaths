# Chantier `series-5e-fractions` — séries « Je vérifie que j'ai compris », Fractions (5e)

## Reprendre ici

_Mis à jour le 2026-12-19, chantier clos._

- **État** : fini. 21 modèles neufs publiés, erreurs prévues de 4 publiés, 15 séries rattachées au modèle de chapitre
  (14 typées + Préparation), fichier `5-fractions.json` (PR #4332). Ch. 7 coché dans `cinquieme-progress.md`.
- **Prochaine action** : aucune ; chapitre suivant de 5e : `/series-chapitre 5`.
- **En attente de David** : rien.
- **Worktree** : aucun.

---

## Chapitre (prod, lecture seule, 2026-12-19)

- Modèle de chapitre **« Ajouter des parts différentes : les fractions »**, `9fdd8984-fa1b-4662-93e1-5c26be7d421a`,
  grades `5`, `draft`, six sections dont « Préparation ». Chapitres de classe liés : **0**. Aucune série rattachée.
- 4 points reliés. Arbre (`curriculum_points.node_id`) : 5-025 (comparer) → « ordre » (`de32728f`), sous « Fractions :
  sens et écritures » ; 5-026 (additionner, dénominateurs quelconques), 5-123 (soustraire), 5-027 (problèmes) →
  « addition et soustraction » (`bd15426a`), sous « Fractions : calculs ». Aucun autre point de 5e sous ces deux
  notions.
- BO : ni démonstration, ni algorithme, ni approfondissement. Automatismes : fractions égales (2/3 = …/15),
  comparer (2/7 et 5/7 ; 8/12 et 8/21 ; 3/4 et 7/18 ; 8/3 et 6/7), 17/5 = 3 + 2/5, 3/5 + 4/5 ; 1 − 2/3 ; 4/7 − 2/21 ;
  3 + 2/5 ; 2/5 + 1/4.

## Inventaire (prod, publiés, 2026-12-19)

Modèles publiés des nœuds « ordre », « addition et soustraction », « égalité de fractions », « simplification »
(6e à 3e), exportés et lus variation par variation ; `question:specs --file` sur les 13 de 5e : code 0, specs vertes.

| Nœud                     | 5e                                                                                                                                                                                                              | 6e (empruntables)                                                                                                                                   |
| ------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------- |
| ordre                    | 7abb09ef (comparer à 1, choix), 514dab07 (dénominateurs multiples, choix)                                                                                                                                       | cartes a913a8ff ; ded942cf (V/F) ; afcce2a3 (Méthode) ; afebbb91, 6818662d, 259a0b26, 228b1620 (signe) ; 83c835bb, c360d588 (ranger) ; 7ff1ac44, …  |
| égalité de fractions     | —                                                                                                                                                                                                               | carte e4a21734 ; 7e9646e1 (V/F) ; 7760e9be (Méthode) ; 5aa1d44c, c6fe3cbf, 635bbc32, d568cedb ; eae76a51 (même dénominateur, v1 quelconques)        |
| addition et soustraction | même dénominateur : ae988cc8, 2af592ca, 7d12a172, f92d63a6, 4e1ed43e ; multiples : 71ee6212, e100ea6c, 79a9aaa1 ; entier : 176e619d ; problèmes : a6e5acf2 (multiples), b30d199c (quelconques, erreurs prévues) | carte eff1e5f7 ; ec3a7e7d (V/F) ; ed1681f3, fabab9f8, c848b5a4, 8a1aa881 (Méthodes) ; 58bbee5d, c99be374, ddf5d292, 2ff6e717 ; 5cd25c2b (problèmes) |

**Aucun Cours ni Méthode de 5e.** Le seul geste propre à la 5e, les **dénominateurs quelconques** (multiple commun,
ch. 5), n'a qu'un modèle de 5e (b30d199c, problèmes) ; la 6e en a deux variations sans erreur prévue (c99be374 v1,
ddf5d292 v2).

**Erreurs prévues** : 11 des 13 modèles de 5e n'en ont pas. Retenus sans erreur, à compléter dans le lot :
**71ee6212** (2 var.), **e100ea6c**, **176e619d** (2 var.), **79a9aaa1** (2 var.). Les autres retenus en ont, ou sont
des choix.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-19)

Données : [`questions/series-5e-fractions-composition.py`](../../wip/questions/series-5e-fractions-composition.py) (totaux par
script). Page à cocher : https://claude.ai/artifact/YMkZgYWorV9LQtmhEGERen.

| Partie                                     | Groupes (rangement) · types                                                                                                                                           | Séries | À écrire |
| ------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ | -------- |
| 1. Comparer des fractions                  | Mettre deux fractions au même dénominateur C M A · Comparer des fractions C M A P · Bilan (14) ; tous rangés sous « ordre »                                           | 8      | 12       |
| 2. Additionner et soustraire des fractions | Additionner et soustraire des fractions C M A · Problèmes d'addition et de soustraction de fractions M P · Bilan (14) ; tous rangés sous « addition et soustraction » | 6      | 9        |
| Préparation                                | Fractions égales, comparer et additionner en 6e : e4a21734 (carte), c6fe3cbf v0, afebbb91 v0, 228b1620, 7ff1ac44 v0, 58bbee5d v0, c99be374 v0, ddf5d292 v0            | 1      | 0        |

14 séries typées + 1 de Préparation, **93 questions + 3 cartes** dans le bloc (compte du script) ; Préparation 7
questions + 1 carte. **21 modèles à écrire** (`grades: ['5']`) : 3 cartes, 3 vrai/faux, 6 Méthodes (dont 3 étapes à
ranger), 6 Applications (dont 1 au signe, 1 à ranger), 3 Problèmes. Chaque groupe a un nom de groupe. Empruntés à la
6e dans le bloc : 7e9646e1 v0, 7760e9be, 5aa1d44c v0, eae76a51 v1, ded942cf v0 et v1, afcce2a3, afebbb91 v1, 6818662d
v0, 259a0b26, 83c835bb v1, ec3a7e7d v0 et v2, ed1681f3, fabab9f8, 2ff6e717, c848b5a4 v1 et v2, 8a1aa881 v1.

Écartés : les 5 modèles de 5e à même dénominateur (niveau 6e, sans erreur prévue), a6e5acf2 (b30d199c le couvre en
dénominateurs quelconques), 7abb09ef (comparaison à 1, couverte par 6818662d), c99be374 v1 et ddf5d292 v2 (A5, A6
neufs, avec erreurs prévues), les cartes de 6e a913a8ff et eff1e5f7 (sans le cas quelconque).

### Questions posées à David

1. Découpage et composition : oui ? Recommandation : oui.
2. Préparation, `niveauxPreparation: ["6"]`, et `niveauxAcceptes: ["6"]` pour les emprunts du bloc ? Recommandation :
   oui.
3. Erreurs prévues des 4 publiés de 5e repris (71ee6212, e100ea6c, 176e619d, 79a9aaa1) dans ce chantier ?
   Recommandation : oui.
4. Applications de « Comparer des fractions » à 10 questions : chacune est un exemple du BO ou un cas que la 6e ne
   fait pas (même numérateur, comparer à 1, multiples, quelconques, ranger) ; les garder ? Recommandation : oui.

### Réponse de David (2026-12-19)

« je te suis », en réponse au message qui donnait une recommandation pour chacune des quatre questions (lu comme aux
chapitres précédents, où « je valide » valait pour toutes) : composition validée ; **2. oui**
(`niveauxPreparation: ["6"]`, `niveauxAcceptes: ["6"]`) ; **3. oui** (erreurs prévues des 4 publiés de 5e dans ce
chantier) ; **4. oui** (Applications de « Comparer des fractions » gardées à 10).

## Lot des modèles : phase 0 (proposée le 2026-12-19)

21 modèles neufs, en brouillon, `grades: ['5']`, un point de 5e par modèle, rangement = nœud du point (vérifié en
prod : 5-025 sur « ordre » ; 5-026, 5-123, 5-027 sur « addition et soustraction »). Formes : **Cours** = 3 cartes
(`courseCard`, chacune un modèle à part) et 3 vrai/faux, `intent: course` ; **Méthodes** = choix **simple**, sans
calcul, ou étapes à ranger, `intent: method` ; Applications et Problèmes à saisie, sauf A3 (signe), A4 (ranger) et P1
(choix). Chaque variation a un coup de pouce et une correction en étapes (sans « 1. » en tête). Énoncés selon
[enonces-redaction.md](../../pratiques/enonces-redaction.md) : phrase à trou, consigne commune en `exerciseInstruction`
(`Calcule.`, `Complète.`, `Complète avec le signe qui convient.`), `$$…$$` seule ou en fin de phrase. Entiers
positifs seulement ; aucune variable `e` ni `i`. Titres grepés en prod le 2026-12-19 : les 21 sont libres.
**Résultats** : fraction attendue sous toute forme égale ? Non : **fraction irréductible** demandée (consigne
`Donne le résultat sous la forme d'une fraction irréductible.`), tirages qui la gardent à numérateur et dénominateur
≤ 99. **Erreurs prévues** : trois par case à saisie, parcourues par script sur tous les tirages (aucune égale à la
réponse ni à une autre de la case ; sinon garde `{{if}}`). Les choix n'en reçoivent pas : le piège de chaque option va
dans la correction. Question d'accès : personne ne lit rien de neuf (brouillons, visibles des seuls admin et prof).

**A. Mettre deux fractions au même dénominateur** (« ordre », 5-025)

1. C1 « Cours : le dénominateur commun de deux fractions », carte : un dénominateur commun à $\frac{a}{b}$ et
   $\frac{c}{d}$ est un multiple commun de b et de d ; si d est un multiple de b, c'est d ; sinon on cherche dans la
   table du plus grand (4 et 6 → 12) ; b × d convient toujours, mais n'est pas toujours le plus petit ; on multiplie
   numérateur **et** dénominateur par le même nombre ($\frac{3}{4} = \frac{9}{12}$, $\frac{5}{6} = \frac{10}{12}$).
2. C2 « Cours : vrai ou faux sur le dénominateur commun », 4 var. (nombres tirés) : « b × d est un dénominateur commun
   à 1/b et 1/d » (vrai) ; « b + d est un dénominateur commun » (faux) ; « b × d est le plus petit dénominateur
   commun » quand il ne l'est pas (faux) ; « m est un dénominateur commun » avec m multiple commun (vrai).
3. M1 « Méthode : choisir un dénominateur commun », choix simple, 3 var. (d multiple de b → d ; premiers entre eux →
   b × d ; ni l'un ni l'autre → le plus petit multiple commun) ; pièges : b + d, le plus grand des deux quand ce n'est
   pas un multiple de l'autre, la différence d − b.
4. M2 « Méthode : les étapes pour mettre deux fractions au même dénominateur », 4 étapes à ranger (chercher un
   multiple commun à b et d ; trouver par combien multiplier chaque dénominateur ; multiplier numérateur et
   dénominateur par ce nombre ; écrire les deux fractions), nombres tirés (ni multiples ni premiers entre eux).
5. A1 « Le plus petit dénominateur commun de deux fractions », phrase à trou « Le plus petit dénominateur commun à
   $\frac{1}{b}$ et $\frac{1}{d}$ est ? », 2 var. : b, d ≤ 12, ni multiples ni premiers entre eux (ppcm < b × d) ;
   premiers entre eux. Erreurs prévues : v0 → b × d, b + d, le plus grand des deux ; v1 → b + d, le plus grand des
   deux, b × d − 1 remplacé par un autre piège vrai si le script le refuse (le plus petit commun « à vue », max × 2).
6. A2 « Écrire deux fractions avec un dénominateur commun donné », `Complète.`, $\frac{a}{b} = \frac{?}{L}$ et
   $\frac{c}{d} = \frac{?}{L}$ (deux cases), 2 var. : dénominateurs de 6 à 15 (12 et 18 → 36 ; 9 et 15 → 45) ; l'un
   premier (4 et 7 → 28). Erreurs prévues par case : a + (L − b) (ajouter au lieu de multiplier), a × L ÷ d (le
   facteur de l'autre fraction), a (numérateur inchangé).

**B. Comparer des fractions** (« ordre », 5-025)

7. C3 « Cours : comparer deux fractions de dénominateurs quelconques », carte : même dénominateur → les numérateurs ;
   même numérateur → la plus grande a le plus petit dénominateur ; une plus grande que 1, l'autre plus petite ; sinon
   on les écrit avec un même dénominateur ; exemple du BO $\frac{3}{4}$ et $\frac{7}{18}$ → $\frac{27}{36}$ et
   $\frac{14}{36}$.
8. C4 « Cours : vrai ou faux pour comparer des fractions », 3 var. (nombres tirés) : « la plus grande est celle qui a
   le plus grand numérateur » (faux, contre-exemple tiré) ; « pour comparer a/b et c/d, on peut les écrire avec le
   dénominateur L » (vrai) ; « a/b et ka/kb sont égales » (vrai).
9. M3 « Méthode : les étapes pour comparer deux fractions », 4 étapes à ranger (chercher un dénominateur commun ;
   écrire chaque fraction avec ce dénominateur ; comparer les numérateurs ; conclure pour les fractions de départ),
   nombres tirés.
10. A3 « Comparer deux fractions de dénominateurs quelconques », `Complète avec le signe qui convient.`, choix
    < = >, 2 var. : dénominateurs premiers entre eux (2/5 et 3/7) ; ppcm < produit (3/4 et 7/18) ; jamais égales,
    les deux plus petites que 1, numérateurs et dénominateurs tous différents (ni même numérateur ni même
    dénominateur).
11. A4 « Ranger des fractions de dénominateurs différents », bloc ranger, ordre croissant, 2 var. : dénominateurs 3,
    4, 6 (12) ; 4, 5, 10 (20) ; trois fractions distinctes plus petites que 1, ordre des numérateurs ≠ ordre des
    fractions (piège tiré).
12. P1 « Problème : qui en a le plus ? », choix simple, 2 var. : Ana a lu les a/b de son livre, Hugo les c/d du même
    livre ; deux bouteilles identiques remplies aux a/b et aux c/d ; options nommées (« Ana », « Hugo », « autant l'un
    que l'autre »), jamais égales, dénominateurs quelconques.

**C. Additionner et soustraire des fractions** (« addition et soustraction »)

13. C5 « Cours : additionner et soustraire des fractions de dénominateurs quelconques », carte : même dénominateur →
    on ajoute (ou retranche) les numérateurs ; sinon, d'abord un même dénominateur ; un entier s'écrit comme une
    fraction (3 = 15/5) ; exemples du BO : 2/3 + 1/4 = 8/12 + 3/12 = 11/12 ; 1 − 2/3 = 1/3 ; on simplifie le
    résultat. (5-026)
14. C6 « Cours : vrai ou faux sur les sommes de fractions de dénominateurs quelconques », 3 var. (nombres tirés) :
    « a/b + c/d = (a + c)/(b + d) » (faux) ; « a/b + c/d = ad/bd + cb/bd » (vrai) ; « a/b − c/d = (a − c)/(b − d) »
    (faux). (5-026 ; v2 5-123 → un seul point : **5-026**)
15. M4 « Méthode : la première étape d'une somme de fractions », choix simple, 2 var. (+, −) : écrire les deux
    fractions avec le dénominateur L ; pièges : ajouter numérateurs et dénominateurs, écrire a/b avec le dénominateur
    d, multiplier les deux fractions. (5-026)
16. M5 « Méthode : les étapes pour soustraire deux fractions », 4 étapes à ranger (chercher un dénominateur commun ;
    écrire chaque fraction avec ce dénominateur ; soustraire les numérateurs ; simplifier si on peut), nombres tirés.
    (5-123)
17. A5 « Additionner deux fractions de dénominateurs quelconques », `Calcule.` + consigne d'irréductible, 2 var. :
    premiers entre eux (2/5 + 1/4) ; ppcm < produit (5/6 + 3/8). Erreurs prévues : (a + c)/(b + d), (a + c)/L
    (numérateurs sans les multiplier), (ad + bc)/(bd) non simplifiée quand L < bd (v1), sinon a·c/(b·d). (5-026)
18. A6 « Soustraire deux fractions de dénominateurs quelconques », mêmes formes, 2 var., a/b > c/d. Erreurs prévues :
    (a − c)/(b − d) (b > d, sinon remplacée), (a − c)/L, (ad + bc)/L (addition au lieu de soustraction). (5-123)

**D. Problèmes d'addition et de soustraction de fractions** (« addition et soustraction », 5-027)

19. M6 « Méthode : quel calcul pour un problème de parts », choix simple, 2 var. : ce qui reste après deux parts →
    1 − (a/b + c/d) (pièges : 1 − a/b + c/d, a/b + c/d, a/b × c/d) ; de combien la part de l'un dépasse l'autre →
    a/b − c/d (pièges : a/b + c/d, c/d − a/b, 1 − a/b).
20. P2 « Problème : de combien de plus ? », saisie, fraction irréductible, 2 var. : Paul a fait les a/b du trajet,
    Léa les c/d, de quelle fraction du trajet Paul est-il en avance ; un réservoir passe des a/b aux c/d de sa
    capacité, quelle fraction a été utilisée. Erreurs prévues : (a − c)/(b − d), a/b + c/d, 1 − c/d.
21. P3 « Problème : ce qui reste après trois parts », saisie, fraction irréductible, 2 var. : budget (1/3 loyer, 1/4
    courses, 1/6 loisirs, nombres tirés) ; journée (sommeil, école, repas). Erreurs prévues : la somme des trois parts,
    1 − la première part, 1 − (a + c + f)/(b + d + g).

**E. Erreurs prévues des 4 publiés de 5e repris** (`export-question-templates.ts`, puis
`update-published-questions.ts` lancé par David ; seuls `expectedErrors` et leurs specs changent)

- 71ee6212 (a/c + b/(cd), 2 var.) : (a + b)/(c + cd), (a + b)/(cd), (a + bd)/(cd) (la mauvaise fraction multipliée).
- e100ea6c (a/c − b/(cd)) : (a − b)/(cd − c), (a − b)/(cd), (ad − b)/c (dénominateur pas changé).
- 176e619d (b/a + c, c + b/a) : (b + c)/a, (b + c)/(a + 1) (c lu c/1), (bc)/a remplacée par un autre piège si le script
  le refuse.
- 79a9aaa1 (a/c + bd/(cd), 2 var.) : (a + bd)/(c + cd), (a + bd)/(cd), (a + b)/(cd).

### Question à David

Phase 0 du lot : oui ? Recommandation : oui.

### Réponse de David

« oui » (2026-12-19) : phase 0 du lot validée telle quelle.

## Lot des modèles (2026-12-19)

- Générateur `docs/wip/questions/series-5e-fractions.py` (sur la branche du lot) → 21 modèles dans
  `scripts/questions/5e-series-fractions/`, `grades ['5']`. Contrôles sur tous les tirages : 1 854 cases à saisie,
  erreurs distinctes de la bonne réponse et entre elles, contrôles métier OK. `question:specs` : 21/21 verts, aucun
  avertissement. Simulation `create-questions` contre la prod : 21 à créer, 0 déjà en base.
- Retouches vues à l'essai : P3, correction au dénominateur commun (PPCM des trois, plus le produit) et une étape
  « Il reste … » de plus ; P2 et P3, article « le » retiré devant une fraction de numérateur 1 (« dépense $\frac15$ »).
- Erreurs prévues des 4 publiés : générateur `docs/wip/questions/series-5e-fractions-erreurs.py` (instantané
  `5e-series-fractions-publies/` → `5e-series-fractions-erreurs/`), lot `fractions-erreurs-5` de
  `update-published-questions.ts`. 3 455 tirages énumérés (plages `!cd(x)` respectées) ; gardes `{{if}}` :
  71ee6212 (a = b : (ad + b)/c), e100ea6c (a = b : (a − bd)/(cd)), 176e619d (bc/a qui coïncide : (b + c)/(a + c)),
  79a9aaa1 ((a + b)/(cd) qui coïncide : (a + b)/(c + cd)). Seuls `expectedErrors` et les specs changent (contrôlé
  par script). Simulation : 4 cibles, specs vertes.
- Essai local : 21 brouillons créés en base locale, page à cocher sans accolade ni `undefined`, aperçu admin de M2,
  A2, A4, P3 (`pnpm voir`) : rendu juste, 0 erreur de console.

## Rangement et fichier des séries (2026-12-19)

- 21 brouillons créés en prod par David. Migration de rangement générée (21 rangés : 5-025 sous « ordre » ; 5-026, 5-123,
  5-027 sous « addition et soustraction »). Test `migrations-rangement-tags` vert avec, rouge sans (4 échecs, corps
  neutralisé puis remis). `security-auditor` : aucun bloquant (non bloquants : statut `draft` non vérifié par la
  migration, verrou de table le temps de l'UPDATE, comme les lots déjà passés). PR #4327 mergée.
- Fichier des séries : générateur `docs/wip/questions/series-5e-fractions-fichier.py` → 15 séries (14 + Préparation),
  104 items. Simulation : seulement les refus « pas publié » des 21 brouillons.
- Question d'accès : David, « oui » (personne ne gagne d'accès). `db:migrate` lancé par David : la migration seule
  appliquée. Prod : 12 modèles sous « ordre » (5-025), 9 sous « addition et soustraction » (5-026, 5-123, 5-027).

## Publication et essai local des séries (2026-12-19)

- Relecture : « je valide » (David). `publier-lot --publier` par David : 21/21 publiés.
- Essai local : modèle « Fractions 5e (essai) » `5e5e0000-…-0061`, chapitre `…-0062` de 6B West Bay, Préparation
  `…-0063` ; 21 brouillons locaux publiés en SQL ; 5 empruntés absents en local ôtés de la copie (ec3a7e7d, ed1681f3,
  fabab9f8, c848b5a4, 8a1aa881). 15 enregistrées, rattachées, publiées ; relance : 0 écrit. Capture prof (`--ordi`) :
  Préparation dans sa section, deux parties, groupes, bilans en fin de partie, 0 erreur de console.
- Simulation contre la prod : 15 séries prêtes.

## Fin (2026-12-19)

- Erreurs prévues : `update-published-questions --lot fractions-erreurs-5 --publier` par David, 4/4 relus conformes.
- Séries : `creer-series-chapitre --publier` par David : 15 enregistrées, 15 rattachées, 0 publication (aucun chapitre
  de classe lié). Prod : 14 séries typées avec notion et partie, 1 de Préparation dans sa section. PR #4332.
- Préparations des niveaux suivants : la ligne du ch. 2 de 4e (« Multiplier des fractions ») attendait les séries de
  fractions de 5e ; proposé à David d'y ajouter la carte de 5e « Cours : le dénominateur commun de deux fractions »
  (`629a0a85`), qui rappelle qu'on multiplie numérateur et dénominateur par le même nombre. David : « oui » ;
  `--publier` par David : Préparation complétée (+ 1, en n° 3), vérifié en prod ; PR #4337.
  3e : rien n'attendait ce chapitre.
