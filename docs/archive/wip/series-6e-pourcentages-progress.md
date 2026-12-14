# Chantier `series-6e-pourcentages` — séries « Je vérifie que j'ai compris », fractions et pourcentages (6e)

## Reprendre ici

_Mis à jour le 2026-12-14, chantier clos (PR du fichier des séries)._

- **État** : chantier clos : 24 modèles neufs publiés, 31 modèles repris avec leurs erreurs prévues, 25 séries en prod
  (rattachées au modèle de chapitre, aucun chapitre de classe lié), journal d'année coché · **Prochaine action** :
  aucune · **En attente de David** : Préparation « Pourcentages » du ch. 7 de 3e, à ouvrir par un Cours de 6e (voir
  « Après le merge ») · **Pièges en cours** : aucun · **Worktree / branche** : aucun.

---

## Chapitre (prod, lecture seule, 2026-12-14)

- Modèle de chapitre **« Calculer une part : fractions et pourcentages »**, `5a022c1f-1ca8-4c19-8430-22ef04eee701`,
  grades `6`, `draft`. Chapitres de classe liés : **0**. Aucune série rattachée. Nom court : « 6e ».
- 11 points reliés : 6-105 (définition d'un pourcentage), 6-106 (écritures : virgule, fraction, mixte, %), 6-131
  (appliquer une fraction à un entier), 6-135 / 6-205 (additionner / soustraire), 6-136 (fraction × entier), 6-137
  (problèmes), 6-138 (inventer des problèmes), 6-139 (sens d'un %), 6-140 (proportion en %), 6-141 (appliquer un %).
- Arbre : « Nombres et calculs › Fractions : calculs » (`20b2daba`, 6-137, 6-138) › « fraction d'une quantité »
  (`30897b1d`, 6-131), « multiplication » (`ba8077bb`, 6-136), « addition et soustraction » (`bd15426a`, 6-135,
  6-205) ; « Proportionnalité › Pourcentages » › « définition » (`eca7dd32`, 6-105, 6-139), « calculs de
  pourcentages » (`a013145c`, 6-140, 6-141) ; 6-106 sous « Nombres et calculs › Décimaux : numération », ses modèles
  sous « forme fractionnaire » (`1756bff9`).
- BO (`cycle-3/6-nombres.md`) : additionner et soustraire avec un dénominateur multiple de l'autre (2/3 + 1/6) ;
  fraction opérateur sur un entier (le quart de 7 = 1/4 × 7) ; pourcentages « dans des cas simples » ; ni
  démonstration, ni algorithme, ni approfondissement.

## Inventaire (prod, publiés, 2026-12-14)

43 modèles exportés (scratchpad) et lus variation par variation : 31 de 6e sur les points, 10 de CM1-CM2, 2 de 5e.
**Aucun Cours** (sauf deux « À savoir » : ece43e92, f9e9637c v1), **aucune Méthode** de 6e. 6-138 n'a aucun modèle.

| Point        | Modèles publiés de 6e (id8, variations)                                                                         |
| ------------ | --------------------------------------------------------------------------------------------------------------- |
| 6-131        | c9c3a8a3 (2), 0be55013 (3), 8ffdbdb1 (2), 9293eb9a (2), ece43e92 (1, choix « de » = ×)                          |
| 6-136        | 378aa770 (2), 53045ec4 (1), 5af91ef2 (1)                                                                        |
| 6-135, 6-205 | 58bbee5d (3), c99be374 (2), ddf5d292 (3), 2ff6e717 (1)                                                          |
| 6-137        | 5cd25c2b (6)                                                                                                    |
| 6-105, 6-139 | 62590cd3 (1), 8fd459da (2), f9e9637c (5)                                                                        |
| 6-106        | 81a64b0a, c1a83c8f (1, doublons), 000368e1 (3), 5d7726eb (1), a2ae7206 (7), a153437d (5), c178356b (2)          |
| 6-140, 6-141 | 35754c24 (1), 5c8a6da6 (2), 0e4284e3, 625ef069, 75b46e1c, 892540a1, ab9fa42c, fc34853f (1 chacun), f2ffb9fd (3) |
| CM1-CM2      | ef1ed0ce, cf85bd1b, c257a672, 13ccf7b1, a14767bc, 1170d061 (Préparation) ; acfdddb3, 884908d3, edb7fca8         |

**Erreurs prévues** (`question:specs --file` sur l'export) : 31 modèles retenus, 39 variations sans erreur prévue
(liste `ERREURS_A_ECRIRE` du fichier de composition). Avec leurs erreurs : a153437d, a2ae7206, c178356b, f2ffb9fd,
000368e1 v1-v2, 8fd459da v1, 58bbee5d v1-v2, 0be55013 v1-v2, 5cd25c2b v4-v5, f9e9637c v3-v4, 5c8a6da6 v1.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-14)

Données : [`questions/series-6e-pourcentages-composition.py`](../../wip/questions/series-6e-pourcentages-composition.py).
Page à cocher par série : https://claude.ai/artifact/3zDdnsNqAhJk88yx6c5PMb (capacité `db`).

| Partie                                     | Groupes · types (rangement)                                                                                                                                                                                                | Séries | À écrire |
| ------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ | -------- |
| 1. Appliquer une fraction                  | Fraction d'un nombre C M A (fraction d'une quantité) · Multiplier une fraction par un entier C A (multiplication) · Bilan (11, Fractions : calculs)                                                                        | 6      | 6        |
| 2. Additionner et soustraire des fractions | Additionner et soustraire C M A (addition et soustraction) · Problèmes de fractions M P (Fractions : calculs) · Bilan (11, Fractions : calculs)                                                                            | 6      | 6        |
| 3. Les pourcentages                        | Sens d'un pourcentage C A (définition) · Virgule, fraction, pourcentage C M A (forme fractionnaire) · Appliquer un pourcentage C M A · Exprimer une proportion en pourcentage C M A (calculs de pourcentages) · Bilan (18) | 12     | 12       |
| Préparation                                | Calculer avec des fractions au CM1 et au CM2 : ef1ed0ce v1 · cf85bd1b v1 · c257a672 · 13ccf7b1 v1 · a14767bc · 1170d061 v1                                                                                                 | 1      | 0        |

25 séries, 134 questions (compte par script). **24 modèles à écrire** (`grades: ['6']`) : 7 cartes, 7 vrai/faux, 10
Méthodes (diviser d'abord, résultat non entier, même dénominateur ×2, entier − fraction, quel calcul pour un
problème, quel énoncé pour un calcul, fraction → %, décimal → %, p % de N de tête, proportion → %). Ni
Démonstrations ni Algorithmes. Écartés : doublons (81a64b0a, 000368e1 v1, f2ffb9fd v2), a2ae7206 (automatisme du
ch. 1), dénominateurs quelconques (c99be374 v2, ddf5d292 v3 : 5e), pourcentages de 5e (ade95ae4, 950cfa36),
Méthodes de 3e.

### Questions posées à David

1. Découpage et composition : oui ? Recommandation : oui.
2. Bilan de la partie 3 sous « Pourcentages » (« forme fractionnaire » est sous « Décimaux : numération », aucun
   nœud commun) ? Recommandation : oui.
3. Préparation « Calculer avec des fractions au CM1 et au CM2 », `niveauxPreparation: ["CM1", "CM2"]`, et erreurs
   prévues des 31 modèles repris (39 variations) écrites dans ce chantier (phase 0 à part) ? Recommandation : oui.
4. 6-138 « Inventer des problèmes » couvert par M6 (« quel énoncé se résout par ce calcul ? », choix) ?
   Recommandation : oui.

### Réponse de David (2026-12-14)

« je valide » : découpage et composition validés ; **2.** bilan de la partie 3 sous « Pourcentages » ; **3.**
Préparation « Calculer avec des fractions au CM1 et au CM2 », `niveauxPreparation: ["CM1", "CM2"]`, erreurs prévues
des modèles repris dans ce chantier (phase 0 à part) ; **4.** 6-138 couvert par M6.

Correction relevée en écrivant la phase 0 : 5cd25c2b v1 (parts 1/m et 1/n du gâteau, m et n de 2 à 12) tire des
dénominateurs quelconques (1/4 + 1/6), programme de 5e, comme les variations déjà écartées ; proposée hors de la série
Problèmes (5 questions au lieu de 6 ; 133 questions en tout).

## Lot des modèles : phase 0 (proposée le 2026-12-14)

24 modèles neufs, en brouillon, `grades: ['6']`, un point de 6e par modèle, rangés sous le nœud de leur groupe
(« fraction d'une quantité », « multiplication », « addition et soustraction », « Fractions : calculs »,
« définition », « forme fractionnaire », « calculs de pourcentages »). Formes : **Cours** = 7 cartes (`courseCard`,
chacune un modèle à part, non évaluable) et 7 vrai/faux de 3 variations ; **Méthodes** = choix **simple** de la
démarche, sans calcul. Chaque variation a un coup de pouce et une correction. Aucune case à saisie : pas d'erreur
prévue (une case à choix n'en prend pas) ; le piège de chaque mauvaise option va dans la correction. Titres préfixés
« Cours : », « Vrai ou faux : », « Méthode : », distincts de la prod (vérifié par la simulation). Nombres tirés
partout où l'énoncé en a ; dénominateurs « l'un multiple de l'autre » seulement (BO 6e) ; pourcentages « cas
simples » (10, 20, 25, 50, 75 %, tout diviseur ou multiple de 100). Question d'accès : personne ne lit rien de neuf
(brouillons, visibles des seuls admin et prof).

Le détail (énoncés, options, pièges) est celui de la composition, repris tel quel :

- **Fraction d'un nombre** (6-131) : C1 carte « Prendre une fraction d'un nombre » ; C2 vrai/faux (« a/b de n,
  c'est a/b × n » ; « a/b de n, a < b, est plus grand que n » ; « 1/q de n, c'est n ÷ q ») ; M1 « a/b de n de tête :
  diviser par b puis multiplier par a » ; M2 « 3/4 de 7 : la fraction 21/4 ».
- **Multiplier une fraction par un entier** (6-136) : C3 carte ; C4 vrai/faux (« a/b × n = (a × n)/(b × n) » faux ;
  « n × 1/b = n/b » ; « a/b × n = n × a/b »).
- **Additionner et soustraire** (6-135, 6-205) : C5 carte ; C6 vrai/faux (« a/d + c/d = (a + c)/(d + d) » faux ;
  « 2/3 + 1/6 = 4/6 + 1/6 » ; « n − c/d = (n × d − c)/d ») ; M3 « a/b ± c/d, d multiple de b : écrire a/b avec le
  dénominateur d » (2 var.) ; M4 « n − c/d : écrire n avec le dénominateur d ».
- **Problèmes de fractions** (6-137, 6-138) : M5 « quel calcul répond à la question ? » (part d'un tout, deux parts
  réunies, ce qui reste) ; M6 « quel énoncé se résout par ce calcul ? » (a/b × n, a/b + c/d, 1 − a/b ; piège : un
  énoncé où manque une donnée), point 6-138.
- **Sens d'un pourcentage** (6-105, 6-139) : C7 carte ; C8 vrai/faux (« p % des élèves, c'est p sur 100 » ;
  « 100 %, ce sont tous les élèves » ; « 50 % = 1/50 » faux).
- **Virgule, fraction, pourcentage** (6-106) : C9 carte ; C10 vrai/faux (« 0,n = n % » faux ; « 3/4 = 0,75 = 75 % » ;
  « a + b/10 = a,b ») ; M7 « a/b en % : fraction égale de dénominateur 100 » ; M8 « décimal en % : multiplier par
  100 ».
- **Appliquer un pourcentage** (6-141) : C11 carte ; C12 vrai/faux (« 10 % de N = N ÷ 10 » ; « p % de N = N − p »
  faux ; « réduction de 20 % sur 30 € : on paie 10 € » faux) ; M9 « p % de N de tête » (50, 25, 75 %).
- **Exprimer une proportion en pourcentage** (6-140) : C13 carte ; C14 vrai/faux (« a sur d, c'est a % » faux ;
  « 1 sur 4 = 25 % » ; « 10k sur 1 000 = k % ») ; M10 « a sur d, d diviseur de 100 : multiplier a et d par 100 ÷ d ».

Bilans : chaque neuf évaluable y entre une fois : partie 1 → C2, M1, M2, C4 ; partie 2 → C6, M3, M4, M5, M6 ;
partie 3 → C8, C10, M7, M8, C12, M9, C14, M10.

## Erreurs prévues des modèles publiés : phase 0 (proposée le 2026-12-14)

31 modèles repris, **39 variations** retenues sans erreur prévue (variations depuis 1, comme l'appli). Chaque erreur
a son message au tutoiement et sa spec `incorrect` ; une erreur qui tombe sur la bonne réponse d'un tirage est
écartée (parcourue par script sur les tirages). L'oubli du symbole % a déjà son message dans le juge : pas d'erreur
prévue pour lui. Ensuite : export, `update-published-questions.ts` en simulation, lancé par David.

**Fractions (partie 1)**

- **c9c3a8a3 v1** (p/q de n, n = q·k → p·k) : k (oubli de × p) ; n × p (oubli de ÷ q) ; n × q ÷ p (fraction
  renversée).
- **c9c3a8a3 v2** (p/q de n, en fraction → p·n/q) : p/(q·n) ; (p·n)/(q·n) ; (p + n)/q.
- **0be55013 v1** (b/c de a·c → a·b) : a (oubli de × b) ; a·c·b (oubli de ÷ c) ; a·c·c ÷ b (renversée).
- **8ffdbdb1 v1** ((b·c)/c × a → a·b) : b·c·a (oubli du dénominateur) ; b (numérateur et dénominateur multipliés).
- **9293eb9a v1, v2** ((b/c) × a·c, dans les deux ordres → a·b) : a·b·c (oubli de ÷ c) ; a (oubli de × b) ; a·c
  recopié.
- **378aa770 v1, v2** (a/b × n, n × a/b → a·n/b) : (a·n)/(b·n) ; a/(b·n) ; (a + n)/b.
- **53045ec4 v1** (a/b × n = n × ? → a/b) : b/a ; (a·n)/b ; n.
- **5af91ef2 v1** (a/b × n, n = b·k → a·k) : a·n (oubli de ÷ b) ; k (oubli de × a) ; a/b (numérateur et
  dénominateur multipliés).

**Fractions (partie 2)**

- **58bbee5d v1** (a/c + b/c) : (a + b)/(2c) ; (a + b)/(c·c) ; (a·b)/c.
- **c99be374 v1** (a/b + c/d, d = b·m) : (a + c)/(b + d) ; (a + c)/d (a/b non réécrite) ; (a·m + c)/(b·d).
- **ddf5d292 v1** (a/b − c/b) : (a + c)/b ; (a − c)/(b·b).
- **ddf5d292 v2** (a/b − c/d, d = b·m) : |a − c|/(d − b) ; |a − c|/d (a/b non réécrite) ; |a·m − c|/(b·d).
- **2ff6e717 v1** (n − c/d) : (n − c)/d ; (n·d + c)/d ; (d − c)/d (n pris pour 1).
- **5cd25c2b v2** (les p/q de N élèves → p·k) : k ; N × p ; N − p·k.
- **5cd25c2b v3** (Inès dépense les p/q de S € → S − p·k) : p·k (la dépense) ; S − k ; S − p.
- **5cd25c2b v4** (mur, a/b + c/d) : (a + c)/(b + d) ; (a + c)/d ; 1 − (a·m + c)/d (le reste).

**Pourcentages**

- **f9e9637c v1** (p % → p sur 100) : 100 − p ; p/100.
- **f9e9637c v2** (n sur 100 → n %) : 100 − n ; n/100 (écrit en %).
- **f9e9637c v3** (tous, la moitié, aucun → 100, 50, 0 %) : 1 (« tous » écrit 1) ; 0,5 ; 2 (« moitié » lue 2).
- **62590cd3 v1** (a % → a/100) : a/10 ; 100/a.
- **8fd459da v1** (a/100 → a %) : 0,a % (la valeur suivie de %) ; 100 − a %.
- **c1a83c8f v1** (décimal → fraction simplifiée, 0,25 → 1/4) : partie décimale sur 10 (25/10) ; 1 sur la partie
  décimale (1/25).
- **5d7726eb v1** (a % → fraction simplifiée) : a/10 ; 1/a ; 100/a.
- **0e4284e3** (50 % de N) : N − 50 ; N × 2 ; N ÷ 50. **625ef069** (25 %) : N ÷ 2 ; N − 25 ; N ÷ 25.
  **fc34853f** (10 % de a·10) : a·100 ; a·10 − 10 ; a ÷ 10. **892540a1** (10 % de a, décimal) : a ÷ 100 ; a − 10 ;
  a × 10. **ab9fa42c** (75 % de N) : N ÷ 4 (oubli de × 3) ; N − 75 ; N ÷ 75. **75b46e1c** (a % de b·10, a = 20, 30, 40) : b·10 − a ; a·b·10 ; b (10 % seulement).
- **35754c24 v1** (a sur d, d diviseur de 100 → a·k %) : a ; d − a ; 100 − a·k.
- **5c8a6da6 v1** (a sur d, d multiple de 100 → a ÷ m %) : a ; a × m ; d − a.

**Préparation**

- **ef1ed0ce v1** (1/k de n) : n × k ; n − k.
- **cf85bd1b v1** (m/k de n) : n ÷ k (oubli de × m) ; n × m ; n × k ÷ m.
- **c257a672 v1** (n × a/d) : (n·a)/(n·d) ; a/(n·d) ; (n + a)/d.
- **13ccf7b1 v1** (a/d + c/d) : (a + c)/(2d) ; (a + c)/(d·d).
- **a14767bc v1** (a/d − c/d) : (a + c)/d.
- **1170d061 v1** (dénominateurs multiples) : somme des numérateurs sur la somme des dénominateurs ; somme des
  numérateurs sur le plus grand dénominateur.

Les cases qui n'en reçoivent que une ou deux (soustraction de même dénominateur, « tous / moitié / aucun ») : je ne
vois pas de troisième erreur d'élève qui ne soit pas inventée ; l'avertissement de `question:specs` sera justifié ici.

### Question posée à David

Les deux phases 0 (24 modèles neufs ; erreurs prévues de 39 variations de 31 modèles), et 5cd25c2b v1 retirée de
la série Problèmes : oui ? Recommandation : oui.

### Réponse de David (2026-12-14)

« oui » : les deux phases 0 validées, et 5cd25c2b v1 retirée de la série Problèmes.

## Lot des modèles : écriture (2026-12-14)

- Worktree `../ubumaths-wt-series-6e-pourcentages`, branche `feat/series-6e-pourcentages`. Générateur
  `docs/wip/questions/series-6e-pourcentages.py` → `scripts/questions/6e-series-pourcentages/` : **24** modèles,
  `grades: ['6']`, brouillons.
- Vérifié : `question:specs` 24/24 importables, specs vertes, sans avertissement, 150/150 tirages ; simulation contre
  la prod : 24 à créer, 0 déjà en base ; créés en base locale (copie dans le scratchpad) ; aperçu admin
  (`pnpm voir --compte admin --chrome --port 5178`) de C1, M6, M3, C6, M9 : 0 erreur de console.

## Erreurs prévues des modèles publiés : écriture (2026-12-14)

- Générateur `docs/wip/questions/series-6e-pourcentages-erreurs.py` (agent `pedagogy-expert`), instantané
  `scripts/questions/6e-series-pourcentages-publies/` → `scripts/questions/6e-series-pourcentages-erreurs/` (31
  modèles, 39 cases, **82** erreurs prévues, 82 specs `incorrect` avec message), lot `pourcentages-erreurs-6`.
- **24 erreurs de la phase 0 écartées** : elles égalent la bonne réponse sur certains tirages (3 000 tirages par
  variation, vrai générateur et vrai juge) ; liste `ECARTEES` du générateur. Exemples : (a + n)/b quand a = n = 2 ;
  100 − p quand p = 50 ; partie décimale sur 10 pour un décimal à un chiffre. Cases restées à une erreur :
  5cd25c2b v3 (S − p), 35754c24 (partie recopiée), c1a83c8f.
- Vérifié : `question:specs` 31/31 vertes, aucun avertissement sur les variations retenues (8 restent, hors séries) ;
  contrôle par script : seuls `expectedErrors` et les specs ajoutées changent ; simulation : 31 cibles, 82 specs
  neuves rouges sur la prod, vertes sur le fichier.

## Écritures en prod et rangement (2026-12-14)

- `create-questions --publier` lancé par David : 24 brouillons (9c28439b, 3dc30826, f68cfe27, e862989b, 278487f5,
  f6b91980, b7b0cfb6, 54d8f5a0, 0473bd3d, eff1e5f7, ec3a7e7d, 52b7b516, a7e84152, 2dabb7ca, d8ee2108, cd20df0e,
  2c122b51, ed1681f3, fabab9f8, c848b5a4, 8a1aa881, 32913db8, 0a69cccf, da43d9e0), ids écrits et commités ; vérifié
  en prod : 24 brouillons `grades {6}`, sans nœud.
- `migration-rangement.ts` → `20261214191514_questions_6e_series_pourcentages_rangement_tags.sql` + fixture ; test
  `migrations-rangement-tags` vert avec (688), **rouge sans** (5 échecs ; fichier écarté puis remis par git).
- `security-auditor` : aucun finding bloquant (gabarit identique à celui de la proportionnalité hors données ; 24 ids
  en prod, brouillons sans nœud ni tag ; question d'accès : personne ne gagne ni ne perd de lecture).
- Fichier des séries (générateur `series-6e-pourcentages-fichier.py`) : 25 séries, 133 questions ; simulation : 41
  refus, tous « pas publié » (les 24 neufs, 17 fois de plus dans les bilans). Fichier fait dans le worktree neuf
  après le merge.

## Après le merge (2026-12-14)

- PR #4080 mergée (`pr:merger`), worktree et branche retirés. `migration list --linked` : 1 en attente, la nôtre.
- `update-published-questions --lot pourcentages-erreurs-6 --publier` lancé par David : 31 modifiés, tous encore
  publiés, relus conformes.
- `db:migrate` lancé par David : seule la migration `20261214191514` appliquée. Vérifié en prod : 24 brouillons
  `grades {6}`, 24 avec nœud, 24 avec point. `publier-lot` simulé : 24 brouillons passent le contrôle.
- `publier-lot --publier` lancé par David après relecture : 24/24 publiés (statut relu en base).
- Fichier des séries généré dans le worktree `series-6e-pourcentages-fichier` : 25 séries, 133 questions. Simulation
  contre la prod : 25 prêtes, 0 refus, 0 chapitre lié.
- Essai local sur une copie (scratchpad) : les 24 modèles neufs, déjà en brouillon en base locale, y sont publiés ;
  modèle de chapitre « (essai) » `6a96e000-…-b1` (sections recopiées du vrai modèle local, sections par défaut du
  chapitre gardées sauf Préparation) lié au chapitre `…-b2` de la classe de 6e locale ; 25 séries enregistrées,
  rattachées, publiées ; relance : rien d'écrit ; page prof (`pnpm voir --ordi`) : Préparation, 3 parties, bilans en
  fin de partie, tableau du prof, 0 erreur de console. Piège : le chapitre de classe neuf reçoit ses sections par
  défaut d'un trigger, en recopier par-dessus les double.
- `creer-series-chapitre --publier` lancé par David : 25 enregistrées, 25 rattachées, 0 publication (aucun chapitre
  lié). Vérifié en prod : 25 séries, 25 rattachements au modèle, la Préparation dans sa section (seule série sans
  partie, voulu), 0 publication. Ids commités.
- Journal d'année (`sixieme-progress.md`) : ch. 8 coché (25 séries), ligne « Préparations à revoir » remplie.
- Préparations des autres années : `troisieme-progress.md`, ch. 7 (Linéaires) : « Pourcentages » sans Cours du
  collège, « en ajouter un en tête quand il existera ». Il existe désormais : 52b7b516 « Cours : un pourcentage »,
  f68cfe27 « Cours : appliquer un pourcentage » (6e). Proposé à David, rien d'écrit.

## Journal

- 2026-12-14 : chapitre retrouvé, 11 points, 43 modèles exportés et lus ; composition et page publiées.
- 2026-12-14 : phases 0 validées ; lot écrit (24), erreurs prévues (82), brouillons en prod, migration de rangement.
