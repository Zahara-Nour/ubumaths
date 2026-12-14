# Chantier `series-6e-fractions` — séries « Je vérifie que j'ai compris », les fractions (6e)

## Reprendre ici

_Mis à jour le 2026-12-14, après #4043 et `db:migrate`._

- **État** : 20 brouillons en prod, erreurs prévues des 12 publiés écrites en prod, #4043 mergée (lot, migration de
  rangement, fichier des séries sans ids) ; la migration `20261214064353` est la seule en attente en prod ·
  **Prochaine action** : après `db:migrate`, vérifier le rangement, puis relecture des 20 brouillons dans
  `/dev/modeles?noeud=6&statut=draft`, `publier-lot` (simulation), et branche `feat/series-6e-fractions-fichier`
  pour l'écriture des séries · **En attente de David** : `publier-lot --publier` (relecture validée), puis écriture des séries (`creer-series-chapitre --publier`, worktree `-fichier`) · **Pièges en cours** : 0 chapitre de
  classe lié · **Worktree / branche** : `../ubumaths-wt-series-6e-fractions-fichier`, `feat/series-6e-fractions-fichier`.

---

## Chapitre (prod, lecture seule, 2026-12-13)

- Modèle de chapitre **« Mesurer ce qui ne tombe pas juste : les fractions »**, `7ee146b4-a51b-4436-8032-e03871d7ac9d`,
  grades `6`, `draft`. Chapitres de classe liés : **0**. Aucune série rattachée. Nom court du niveau : « 6e ».
- 12 points reliés : 6-112 (arrondi de nombres non décimaux), 6-125 (fraction ↔ division), 6-126 (définition du
  quotient), 6-127 (égalités à trous multiplicatives), 6-128 (placer sur une demi-droite), 6-129 (graduer un
  segment), 6-130 (entier, décimal, non décimal), 6-132 (égalités de fractions), 6-133 (comparer), 6-203
  (encadrer), 6-134 (ordonner des fractions), 6-204 (ordonner des nombres mixtes).
- Arbre : 6-125, 6-126, 6-127 → « définition » (`b8bf2b58`) ; 6-128, 6-129 → « droite graduée » (`dca13a87`) ;
  6-130 → « forme décimale » (`7f7ee0a5`) ; 6-132 → « égalité de fractions » (`25eb2be0`) ; 6-133, 6-134, 6-203,
  6-204 → « ordre » (`de32728f`) ; tous sous « Fractions : sens et écritures » (`df0b929e`). 6-112 → « arrondis et
  ordres de grandeur » (`883b5c2e`, Décimaux : numération).
- BO (`cycle-3/6-nombres.md`) : en 6e la fraction prend le sens de **quotient** (3/4, c'est aussi le quart de 3),
  mobilisé en résolution de problèmes ; égalités à trous qui préfigurent a × x = b. Ni démonstration, ni
  algorithme, ni approfondissement (les « prolongements » historiques ne sont pas des points).

## Inventaire (prod, publiés, 2026-12-13)

22 modèles de 6e publiés sur 11 des 12 points, lus variation par variation (export dans le scratchpad).
**Aucun Cours, aucune Méthode, rien sur 6-129** (graduer un segment).

| Point | Modèles publiés (id8)                                                |
| ----- | -------------------------------------------------------------------- |
| 6-112 | 36991abb (4 var. : a/3, a/9, π, calculatrice)                        |
| 6-125 | 93147367 (3), ab257a42 (1)                                           |
| 6-126 | 6fdcdda1 (4), 3e683a73 (2)                                           |
| 6-127 | c415d81d (4)                                                         |
| 6-128 | 0a21fe2f (3), 5f9ba34d (2)                                           |
| 6-129 | —                                                                    |
| 6-130 | 5077e030 (3)                                                         |
| 6-132 | 5aa1d44c (6), 635bbc32 (4), c6fe3cbf (4), d568cedb (4), eae76a51 (2) |
| 6-133 | afebbb91 (3), 6818662d (3), 259a0b26 (1), 228b1620 (1), 727794bb (2) |
| 6-203 | 7ff1ac44 (3)                                                         |
| 6-134 | 83c835bb (5)                                                         |
| 6-204 | c360d588 (3)                                                         |

De CM2, pour la Préparation : 46b9aa11, de02429a, 0d011693, dd7db98e. Écartés : fin de la composition.

**Erreurs prévues manquantes** (`question:specs --file`, numéros de variation depuis 1), modèles retenus :
6fdcdda1 v1-2 ; c415d81d v1-2 ; 93147367 v1 ; ab257a42 v1 ; 5aa1d44c v1-4 ; c6fe3cbf v1-4 ; eae76a51 v2 (case 2) ;
7ff1ac44 v1-3 (cases 1, 2) ; Préparation : 46b9aa11 v1-3, de02429a v1-2, 0d011693 v1-4, dd7db98e v1. **12 modèles à
compléter**. Les autres retenus (placements, choix, rangements, 36991abb) : rien à compléter.

**Ergonomie relevée** (page à cocher) : 0a21fe2f a des tirages à 30 graduations (7 à 11 px entre deux graduations sur
téléphone), 5f9ba34d à 19 px. Défaut des modèles publiés, hors de ce chantier : à inscrire au registre des écarts.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-13)

Données : [`questions/series-6e-fractions-composition.py`](questions/series-6e-fractions-composition.py) (séries,
modèles × quantité, variations retenues, à écrire, notes, écartés). Page à cocher par série :
https://claude.ai/artifact/4tJP97WcvyoFqw87QRbxvQ (capacité `db`).

| Partie                      | Groupes (rangement) · types                                                                                                                                                                                                                      | Séries | À écrire |
| --------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------ | -------- |
| 1. La fraction, un quotient | Fraction et division (définition) C M A P (3 · 2 · 9 · 2) · Entier, décimal ou non décimal (forme décimale) C M A (3 · 2 · 5) · Fractions sur une demi-droite (droite graduée) C M A (2 · 1 · 6) · Bilan (17, « Fractions : sens et écritures ») | 11     | 13       |
| 2. Comparer des fractions   | Égalités de fractions (égalité de fractions) C M A (3 · 1 · 6) · Comparer des fractions (ordre) C M A (3 · 2 · 7) · Encadrer et ranger (ordre) M A (2 · 7) · Bilan (15, « Fractions : sens et écritures »)                                       | 9      | 7        |
| Préparation                 | Les fractions au CM2 : 46b9aa11 v1, v3 ; de02429a v1 ; 0d011693 v1, v4 ; dd7db98e (6 questions)                                                                                                                                                  | 1      | 0        |

20 séries + 1 de Préparation, **104 questions** (calculées par script), **20 modèles à écrire** (`grades: ['6']`) :
4 cartes (fraction quotient, entier/décimal/non décimal, fractions égales, comparer), 5 vrai/faux, 9 Méthodes,
1 problème de partage (sens quotient, 6-125), 1 application « graduer un segment » (6-129). Tous les groupes ont
un nom de groupe (les nœuds s'affichent en minuscule). « Entier, décimal ou non décimal » emprunte 36991abb, rangé
sous les arrondis (6-112) ; sa variation π est écartée (π arrive au ch. 10).

### Questions posées à David

1. Découpage et composition : oui ? Recommandation : oui.
2. Préparation « Les fractions au CM2 », `niveauxPreparation: ["CM2"]` ? Recommandation : oui.
3. Erreurs prévues des 12 modèles repris (8 du chapitre, 4 de la Préparation) : les compléter dans ce chantier, en
   phase 0 à part ? Recommandation : oui.
4. 635bbc32 et d568cedb (égalités de fractions) écartés comme doublons de 5aa1d44c et c6fe3cbf ? Recommandation :
   oui.
5. Graduations trop serrées de 0a21fe2f et 5f9ba34d : inscrire un écart au registre (hors chantier) ?
   Recommandation : oui.

### Réponse de David (2026-12-14)

« je valide tes propositions », en réponse au message qui reprenait la composition et les cinq recommandations :
composition validée ; **2. oui** (Préparation « Les fractions au CM2 », `niveauxPreparation: ["CM2"]`) ; **3. oui**
(erreurs prévues des 12 modèles repris, phase 0 à part) ; **4. oui** (635bbc32 et d568cedb écartés) ; **5. oui** :
écart **V284** inscrit au registre.

## Lot des modèles : phase 0 (proposée le 2026-12-14)

20 modèles neufs, en brouillon, `grades: ['6']`, un point de 6e par modèle, rangement = nœud du point. Formes :
**Cours** = 4 cartes (`courseCard`, chacune un modèle à part, non évaluable) et 5 vrai/faux ; **Méthodes** = choix
**simple** de la démarche, sans calcul, ou étapes à ranger ; nombres tirés partout. Chaque variation a un coup de
pouce et une correction. Les cases à saisie (P1, A1) ont trois erreurs prévues par case, avec leur message au
tutoiement ; ailleurs, les pièges sont les propositions fausses. Titres distincts des modèles de la prod. Question
d'accès : personne ne lit rien de neuf (brouillons, visibles des seuls admin et prof).

**A. Fraction et division** (6-125, 6-126, 6-127 → « définition »)

1. C1 Carte « La fraction, un quotient » : a/b = a ÷ b ; b × a/b = a ; 3/4, ce sont 3 quarts, mais aussi le quart
   de 3 ; 7/4 = 7 ÷ 4 = 1,75. (6-126)
2. C2 Vrai ou faux, 3 var. : « 4 × 3/4 = 3 » (vrai) ; « 3/4 = 4 ÷ 3 » (faux) ; « 7/4 n'existe pas : on ne peut
   pas prendre 7 parts quand il n'y en a que 4 » (faux). ×2 (6-126)
3. M1 « Comment trouver la forme décimale de 3/8 ? » : poser la division 3 ÷ 8 (pièges : écrire 3,8 ; poser
   8 ÷ 3 ; écrire 0,38). ×1 (6-125)
4. M2 « On cherche le nombre manquant : 6 × ? = 4. » : c'est le quotient de 4 par 6, la fraction 4/6 (pièges :
   6/4 ; 4 − 6 ; il n'existe pas, car 4 < 6). ×1 (6-127)
5. P1 Partages, 3 var. (7 m de ruban pour 3 enfants ; 3 pizzas pour 4 ; 5 L de jus dans 8 bouteilles) : la part de
   chacun, sous forme d'une fraction. Erreurs prévues : fraction renversée (3/7) ; quotient de la division
   euclidienne (2) ; différence (7 − 3 = 4). Une valeur approchée (2,33) est refusée par la forme demandée. ×2
   (6-125)

**B. Entier, décimal ou non décimal** (6-130 → « forme décimale » ; M4 : 6-112 → « arrondis et ordres de grandeur »)

6. C3 Carte « Entier, décimal ou non décimal » : a/b est entier si b divise a (12/4 = 3) ; décimal si la division
   s'arrête (7/4 = 1,75) ; non décimal sinon (1/3 = 0,333…) : on en donne une valeur arrondie, 1/3 ≈ 0,33. (6-130)
7. C4 Vrai ou faux, 3 var. : « 1/3 = 0,33 » (faux : valeur arrondie) ; « 12/4 est un nombre entier » (vrai) ; « une
   fraction dont le numérateur est plus grand que le dénominateur est un nombre entier » (faux : 7/4). ×2 (6-130)
8. M3 « Comment savoir si 5/6 est un nombre décimal ? » : poser 5 ÷ 6 et regarder si la division s'arrête (pièges :
   regarder si 5 < 6 ; regarder si 6 est pair ; une fraction n'est jamais un nombre décimal). ×1 (6-130)
9. M4 « Valeur arrondie au centième de 2/3 » : 4 étapes à ranger (poser 2 ÷ 3 jusqu'aux millièmes : 0,666 ;
   regarder le chiffre des millièmes ; 6 ≥ 5, on augmente le chiffre des centièmes ; 2/3 ≈ 0,67). ×1 (6-112)

**C. Fractions sur une demi-droite** (6-128, 6-129 → « droite graduée »)

10. C5 Vrai ou faux, 3 var. : « 7/4 se place entre 1 et 2 » (vrai) ; « pour placer 2/3, on partage l'unité en 2 »
    (faux) ; « 6/3 et 2 sont repérés par le même point » (vrai). ×2 (6-128)
11. M5 « Pour placer 7/4 sur une demi-droite graduée, que fait-on ? » : partager l'unité en 4 parts égales et en
    compter 7 depuis 0 (pièges : partager l'unité en 7 et en compter 4 ; placer le point entre 7 et 8 ; compter 4
    graduations après 7). ×1 (6-128)
12. A1 Graduer un segment, 3 var. : « [AB] mesure 12 cm et représente l'unité ; pour le graduer en tiers, tous les
    combien de cm ? » (4) ; en quarts ou en cinquièmes, longueur tirée ; inverse : « une graduation tous les 3 cm,
    l'unité partagée en 5 : longueur de l'unité ? » (15). Erreurs prévues : produit au lieu du quotient (36) ;
    différence (12 − 3 = 9) ; le nombre de parts recopié (3) ; inverse : quotient au lieu du produit (3 ÷ 5),
    somme (8), la longueur d'une part recopiée (3). ×2 (6-129)

**D. Égalités de fractions** (6-132 → « égalité de fractions »)

13. C6 Carte « Fractions égales » : on multiplie ou on divise le numérateur et le dénominateur par un même nombre non
    nul (3/4 = 15/20 ; 12/18 = 2/3 ; 5 = 20/4). (6-132)
14. C7 Vrai ou faux, 3 var. : « 2/3 = 3/4 : on a ajouté 1 en haut et en bas » (faux) ; « 6/8 = 3/4 » (vrai) ;
    « 5 = 20/4 » (vrai). ×2 (6-132)
15. M6 « Pour compléter 3/4 = ?/20, que fait-on ? » : 20 = 4 × 5, donc on multiplie 3 par 5 (pièges : 20 − 4 = 16,
    on ajoute 16 à 3 ; on multiplie 3 par 20 ; on divise 20 par 3). ×1 (6-132)

**E. Comparer des fractions** (6-133 → « ordre »)

16. C8 Carte « Comparer des fractions » : même dénominateur, la plus grande a le plus grand numérateur ; même
    numérateur, la plus grande a le plus petit dénominateur ; comparer à 1 ; sinon, même dénominateur d'abord.
    (6-133)
17. C9 Vrai ou faux, 3 var. : « 3/7 > 3/5 car 7 > 5 » (faux) ; « 5/4 > 1 » (vrai) ; « 2/3 < 5/6 » (vrai :
    4/6 < 5/6). ×2 (6-133)
18. M7 « Quelle est la méthode la plus rapide pour comparer… ? » 3 var. : 5/9 et 7/9 → comparer les numérateurs ;
    3/4 et 7/5 → comparer chacune à 1 ; 2/3 et 5/6 → écrire 2/3 avec le dénominateur 6 (pièges : les autres
    méthodes et « comparer les dénominateurs »). ×2 (6-133)

**F. Encadrer et ranger** (6-203, 6-204 → « ordre »)

19. M8 « Encadrer 17/5 par deux entiers consécutifs : comment ? » : division euclidienne 17 = (5 × 3) + 2, donc
    3 < 17/5 < 4 (pièges : 17 − 5 = 12, donc entre 12 et 13 ; entre 1 et 7, ses chiffres ; entre 5 et 17). ×1
    (6-203)
20. M9 « Ranger 2 + 1/4 ; 7/4 ; 2 + 1/3 : par quoi commencer ? » : écrire chaque nombre comme un entier plus une
    fraction plus petite que 1 (7/4 = 1 + 3/4) et comparer les entiers (pièges : comparer les dénominateurs ;
    ajouter tous les nombres ; comparer les numérateurs). ×1 (6-204)

Bilans : chaque neuf évaluable (cartes exclues) y entre une fois : partie 1 → C2, M1, M2, P1, C4, M3, M4, C5, M5,
A1 ; partie 2 → C7, M6, C9, M7, M8, M9.

## Erreurs prévues des modèles publiés : phase 0 (proposée le 2026-12-14)

12 modèles repris, **32 cases** sans erreur prévue (numéros de variation depuis 1). Chaque erreur a son message au
tutoiement et sa spec `incorrect` ; aucune ne doit tomber sur la bonne réponse de sa spec (contrôle du générateur).
Deux seulement là où il n'y en a pas trois de réelles. Ensuite : export, `update-published-questions.ts` en
simulation, lancé par David.

**Fraction et division** (6fdcdda1 v1-2 : (b/a) × a ; c415d81d v1-2 : b × ? = a ; 93147367 v1 : b/a, a ∈ {2, 4,
5, 10} ; ab257a42 v1 : (b × a)/a) : 6fdcdda1 → le facteur recopié (a), le produit b × a, le quotient b ÷ a ;
c415d81d → fraction renversée (b/a), différence (a − b), produit (a × b) ; 93147367 → barre lue comme une virgule
(« b,a »), fraction renversée (a ÷ b), numérateur sur 10 (b/10) ; ab257a42 → le dénominateur recopié (a), le
numérateur recopié (b × a), différence (b × a − a).

**Égalités de fractions** (5aa1d44c v1-4 : b/a = ?/(a × c) et ses trois sœurs ; c6fe3cbf v1-4 : (b × c)/(a × c) = ?/a
et sœurs ; eae76a51 v2, case 2 : c/m = ?/D) : on ajoute au lieu de multiplier (b + a × c − a), on recopie le
coefficient (c), on multiplie par le mauvais nombre (b × a × c) ; simplification : on retranche (b × c − a × c + a),
on recopie le coefficient (c), on garde le numérateur (b × c) ; eae76a51 → numérateur recopié (c), ajout
(c + D − m), produit par D (c × D).

**Encadrer** (7ff1ac44 v1-3, cases 1 et 2 : ? < a/b < ?) : case 1 → le dénominateur (b), le reste (r), le quotient
moins 1 ; case 2 → le numérateur (a), le quotient + 2, le quotient lui-même (encadrement non strict).

**Préparation, CM2** (46b9aa11 v1-3, de02429a v1-2, 0d011693 v1-4, dd7db98e v1) : fraction coloriée → renversée
(N/g), coloriée sur non coloriée (g/(N − g)), part non coloriée ((N − g)/N), unités : sur le total des parts
(g/(u × d)) ; repérer un point → graduations comptées depuis 1 (n/(d + 1)), renversée (d/n), un trait de trop
(n + 1)/d ; relations usuelles → numérateur recopié (p), nombre de zéros faux (r × 10, r ÷ 10), somme des
numérateurs et des dénominateurs (v3), 4 − p (v4) ; forme décimale → barre lue comme une virgule (« 1,2 » pour 1/2),
numérateur seul (0,1), renversée (2 pour 1/2).

### Réponse de David (2026-12-14)

« oui » : les deux phases 0 validées telles quelles.

## Lot des modèles : écriture (2026-12-14)

- Worktree `../ubumaths-wt-series-6e-fractions`, branche `feat/series-6e-fractions` (poussée). Générateur
  `docs/wip/questions/series-6e-fractions.py` → `scripts/questions/6e-series-fractions/` : **20** modèles,
  `grades: ['6']`, brouillons, rangement = nœud du point.
- Vérifié : `question:specs` 20/20 sans échec ni avertissement (50 tirages chacun) ; simulation contre la prod :
  20 à créer, 0 déjà en base ; créés en base locale (copie dans le scratchpad) ; aperçu admin (`pnpm voir --compte
admin --chrome`) de P1, A1, M4, M7 : énoncés, cases, choix lisibles, 0 erreur de console.
- Ordre affiché des étapes de M4 (`ranger-attendus.ts`) : `['3', '0', '1', '2']`, pour les deux variations.
- Corrigé en route : le `?` d'un énoncé (`6 × ? = 4`, `3/4 = ?/20`) est lu comme une case → `\ldots` (M2, M6) ;
  `\textcolor` hors `$` (C5, M3).
- A1 v2 : « à quelle distance de A placer le point de a/n ? » au lieu d'une seconde variation « en quarts » (même
  geste que v1) ; mêmes trois erreurs par case.

## Erreurs prévues des modèles publiés : écriture (2026-12-14)

- Générateur `docs/wip/questions/series-6e-fractions-erreurs.py`, instantané `scripts/questions/6e-series-fractions-publies/`
  → `scripts/questions/6e-series-fractions-erreurs/` (12 modèles, **31 cases**, **85** erreurs prévues, une spec
  `incorrect` avec message par erreur), lot `fractions-erreurs-6` de `update-published-questions.ts`.
- Vérifié : `question:specs` 12/12 vertes, sans avertissement ; seuls `expectedErrors` et `testSpecs` changent
  (contrôle par script) ; le générateur vérifie qu'aucune erreur ne tombe sur la bonne réponse de sa spec ni sur
  une autre erreur de la case ; simulation : 12 cibles, les specs neuves rouges sur la prod, vertes sur le fichier.
- Écarts à la phase 0 : eae76a51, la case sans erreur est en **v1** (case 2 : la fraction a déjà le dénominateur
  demandé) : « multipliée pour rien » (× k, × D) ; 93147367 v1 : deux erreurs (barre lue comme une virgule,
  numérateur recopié) ; dd7db98e : la fraction est tirée d'une liste, sans numérateur ni dénominateur en
  variables : virgule décalée d'un rang, dans un sens ou dans l'autre ; 0d011693 v4 : numérateur recopié et « un
  seul quart retiré au lieu d'un demi ».

## Écritures en prod et rangement (2026-12-14)

- `create-questions --publier` lancé par David : 20 brouillons (9df36637, 87122074, 6ee07e5a, d3df5612, 965119df,
  44c2dfb2, e4a21734, 7e9646e1, a913a8ff, ded942cf, d24b7118, 1863c349, 48a4d101, e5617537, 3eaa1c4e, 7760e9be,
  afcce2a3, 09af7f7b, e4978a40, f9c15fcc), ids écrits et commités ; vérifié en prod : brouillons, `grades {6}`,
  sans nœud.
- `update-published-questions --lot fractions-erreurs-6 --publier` lancé par David : 12 modifiés ; vérifié en
  prod : toujours publiés, specs 23/20/27/18/23/16/9/20/19/15/13/9.
- `migration-rangement.ts` → `20261214064353_questions_6e_series_fractions_rangement_tags.sql` + fixture ; test
  `migrations-rangement-tags` vert avec, **rouge sans** (5 échecs ; fichier écarté puis remis depuis une copie).
  `security-auditor` : aucun finding bloquant (gabarit identique à celui de la division, diff vide hors données).
- Fichier des séries `scripts/series/chapitres/6-fractions.json` (générateur `series-6e-fractions-fichier.py`) :
  21 séries, 104 questions ; simulation : 36 refus, tous « pas publié » (les 20 neufs, 16 fois de plus dans les
  bilans).
- PR #4043 mergée par `pr:merger`. `migration list --linked` : seule `20261214064353` en attente.
- `db:migrate` passé par David (seule `20261214064353`) ; vérifié en prod : les 20 brouillons sous leur nœud, avec
  leur point (6-112 ×1, 6-125 ×2, 6-126 ×2, 6-127 ×1, 6-128 ×2, 6-129 ×1, 6-130 ×3, 6-132 ×3, 6-133 ×3, 6-203 ×1,
  6-204 ×1). Simulation `publier-lot.ts` : 20 brouillons passent le contrôle. Autre brouillon de 6e en prod, hors
  chantier : « Trouver la largeur d'un rectangle. » (3a7a5711).
- Relecture des 20 brouillons validée par David (2026-12-14).
- Essai local (worktree `-fichier`) : modèle « Fractions 6e (essai) » `6f7a0000…0001` lié au chapitre `…00d1` de la
  classe locale « NOELIE », Préparation du modèle insérée après le lien, celle par défaut ôtée ; 20 brouillons
  locaux publiés (SQL) ; copie sans 3e683a73, 0a21fe2f, eae76a51, 727794bb (absents en local) : 21 enregistrées,
  rattachées, publiées ; relance = 0 écriture ; `pnpm voir --compte prof` : Préparation, groupes, Bilan en fin de
  partie, 0 erreur de console.
