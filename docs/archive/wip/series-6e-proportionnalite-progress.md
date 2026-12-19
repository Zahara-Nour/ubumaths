# Chantier `series-6e-proportionnalite` — séries « Je vérifie que j'ai compris », la proportionnalité (6e)

## Reprendre ici

_Mis à jour le 2026-12-14, après #4071 — chantier clos._

- **État** : clos. 19 séries en prod, rattachées au modèle de chapitre (`6-proportionnalite.json`, #4071) ; 18 modèles
  neufs publiés et rangés (#4067) ; erreurs prévues de 9 modèles publiés · **Prochaine action** : aucune (ch. 8 :
  `/series-chapitre 6`) · **En attente de David** : rien · **Pièges en cours** : 0 chapitre de classe lié, les
  séries n'arriveront en classe qu'au premier lien · **Worktree / branche** : aucun.

---

## Chapitre (prod, lecture seule, 2026-12-14)

- Modèle de chapitre **« Passer d'une quantité à l'autre : la proportionnalité »**,
  `11034122-b23d-4abd-b109-c49c6d21d34d`, grades `6`, `draft`. Chapitres de classe liés : **0**. Aucune série
  rattachée. Nom court du niveau : « 6e ».
- 6 points reliés : 6-211 (automatisme : le tiers), 6-189 (définition, « prix au kilo »), 6-190 (reconnaître une
  situation), 6-191 (procédures : linéarité ×, +, retour à l'unité), 6-192 (tableau, notations), 6-193 (échelles).
- Arbre : « Proportionnalité » (`57453fce`) › « Situations de proportionnalité » (`4c009853`, 6-191, 6-192) ›
  « caractérisation » (`026bc8f6`, 6-189, 6-190) ; « Proportionnalité › Échelle d'une carte » (`059b0190`, 6-193) ;
  « Nombres et calculs › Entiers : multiplication › triple et tiers » (`0b3a8645`, 6-211).
- BO (`cycle-3/6-proportionnalite.md`) : ni démonstration, ni algorithme, ni approfondissement ; le « produit en
  croix » n'est pas enseigné ; garder les unités dans les calculs ; tableau avec le nom et l'unité des grandeurs.

## Inventaire (prod, publiés, 2026-12-14)

17 modèles de 6e publiés sur les 6 points, lus variation par variation (export dans le scratchpad) ; 4 de CM1-CM2.
**Aucun Cours** (sauf des « À savoir » à choix : c26597b4, d960edfb v1, 376e7768 v1, 7981dab0 v1), **aucune
Méthode**.

| Point | Modèles publiés (id8)                                                                                                 |
| ----- | --------------------------------------------------------------------------------------------------------------------- |
| 6-211 | 7981dab0 (4 var., double, moitié, tiers, quart)                                                                       |
| 6-189 | d960edfb (3, prix au kilo, par minute), c26597b4 (2, effet), 376e7768 (2, grandeurs)                                  |
| 6-190 | 5600e665 (2, peut-on le calculer ?), 06df72fd (3, 5e-6e), 496ac62e (2), d01e97d6 (2, doublon vertical)                |
| 6-191 | 3cfccd63 (4, retour à l'unité), 057a1424 (4, linéarité +), e0ccaf84 (8), 4b080eed (4), 447b5613 (4, doublon vertical) |
| 6-192 | 3838457d (3, représenter), 33d2cad7 (3, compléter)                                                                    |
| 6-193 | 52bf3fb9 (7, longueur réelle), 5e4e5e9d (7, longueur sur la carte)                                                    |
| CM    | 833b120a (CM1, proportionnel ou pas), 90d6612d (CM2, idem), 1dd68bdd (CM1, problème), 5343077e (CM2, linéarité)       |

**Erreurs prévues** (`question:specs --file` sur l'export) : cases retenues sans erreur prévue → 3838457d v1, v2 ;
4b080eed v1, v3 ; 7981dab0 v2 ; d960edfb v2, v3 ; e0ccaf84 v2, v6 ; 52bf3fb9 v1, v5 ; 5e4e5e9d v1, v5 ; 5343077e
v1, v3 ; 1dd68bdd v2 (variations depuis 1 ; 9 modèles, 16 variations). Les variations retenues ont été choisies,
à intérêt égal, parmi celles qui ont déjà leurs erreurs (e0ccaf84 v7).

## Découpage et composition (validations 1 et 2, proposés le 2026-12-14)

Données : [`questions/series-6e-proportionnalite-composition.py`](../../wip/questions/series-6e-proportionnalite-composition.py)
(séries, modèles × quantité, variations retenues, à écrire, notes, écartés). Page à cocher par série :
https://claude.ai/artifact/SxPS1jzsJWTzc8b9XR4Cc4 (capacité `db`).

| Partie                                           | Groupes · types                                                                                                                                                           | Séries | À écrire |
| ------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ | -------- |
| 1. Reconnaître une situation de proportionnalité | Définition de la proportionnalité C A · Proportionnel ou pas ? C M A · Bilan (12) — tout sous « caractérisation »                                                         | 6      | 7        |
| 2. Calculer avec la proportionnalité             | Double, moitié, tiers, quart C A (triple et tiers) · Tableau de proportionnalité C A · Choisir une procédure C M A · Bilan (11) — sous « Situations de proportionnalité » | 8      | 7        |
| 3. Les échelles                                  | Échelle d'une carte C M A · Bilan (7)                                                                                                                                     | 4      | 4        |
| Préparation                                      | La proportionnalité au CM1 et au CM2 : 833b120a v1 · 90d6612d v2 · 5343077e v1, v3 · 1dd68bdd v2                                                                          | 1      | 0        |

19 séries, 100 questions (total compté par script). **18 modèles à écrire** (`grades: ['6']`) : 7 cartes
(définition, « prix au kilo », reconnaître, double / tiers / « fois plus », tableau, trois procédures, échelle),
5 vrai/faux, 6 Méthodes (tableau de proportionnalité ou non, un contre-exemple suffit, quelle procédure d'après les
nombres ×3, étapes du retour à l'unité, multiplier ou diviser par l'échelle, convertir d'abord). Ni Démonstrations,
ni Algorithmes, ni Problèmes (les Applications sont déjà en contexte). Applications de « Choisir une procédure » :
9 questions, trois par procédure. Écartés : doublons verticaux (447b5613, d01e97d6), périmètre du disque (ch. 10),
schéma en barres (ch. 11), pourcentages (ch. 8), quotients et graphiques (5e).

### Questions posées à David

1. Découpage et composition : oui ? Recommandation : oui.
2. Bilan de la partie 2 (le groupe « Double, moitié, tiers, quart » est rangé sous « Nombres et calculs », sans nœud
   commun avec les deux autres) rangé sous « Situations de proportionnalité » ? Recommandation : oui.
3. Préparation « La proportionnalité au CM1 et au CM2 », `niveauxPreparation: ["CM1", "CM2"]`, et erreurs prévues
   des 11 modèles repris écrites dans ce chantier (phase 0 à part) ? Recommandation : oui.

### Réponse de David (2026-12-14)

« oui » : composition validée ; **2. oui** (bilan de la partie 2 sous « Situations de proportionnalité ») ; **3. oui**
(Préparation « La proportionnalité au CM1 et au CM2 », `niveauxPreparation: ["CM1", "CM2"]` ; erreurs prévues des
modèles repris dans ce chantier, phase 0 à part).

## Lot des modèles : phase 0 (proposée le 2026-12-14)

18 modèles neufs, en brouillon, `grades: ['6']`, un point de 6e par modèle, rangés sous le nœud de leur groupe
(« caractérisation », « triple et tiers », « Situations de proportionnalité », « Échelle d'une carte »). Formes :
**Cours** = 7 cartes (`courseCard`, chacune un modèle à part, non évaluable) et 5 vrai/faux ; **Méthodes** = choix
**simple** de la démarche, sans calcul, ou étapes à ranger. Chaque variation a un coup de pouce et une correction.
Aucune case à saisie : pas d'erreur prévue à écrire (une case à choix n'en prend pas) ; le piège de chaque mauvaise
option est expliqué dans la correction. Titres préfixés « Cours : », « Vrai ou faux : », « Méthode : », distincts des
modèles de la prod (vérifié par la simulation). Le « produit en croix » n'apparaît nulle part (le BO ne l'enseigne
pas). Question d'accès : personne ne lit rien de neuf (brouillons, visibles des seuls admin et prof).

**A. Définition de la proportionnalité · Cours** (6-189, nœud « caractérisation »)

1. C1 Carte « Deux grandeurs proportionnelles » : quand l'une est multipliée (ou divisée) par un nombre, l'autre est
   multipliée (ou divisée) par le même nombre ; on passe de l'une à l'autre en multipliant toujours par le même
   nombre ; exemple : 1 cahier 2 €, 3 cahiers 6 €, 6 cahiers 12 €.
2. C2 Carte « Prix au kilo, par minute, par personne » : c'est la valeur pour 1 ; « 3 € le kilo » : 1 kg coûte 3 €,
   2 kg coûtent 2 × 3 € = 6 € ; « 70 battements par minute » : en 2 min, 2 × 70.
3. C3 Vrai ou faux, 3 var. : « p € le kilo : 1 kg coûte p € » (vrai, prix tiré) ; « le prix est proportionnel à la
   masse : 2 kg de plus coûtent 2 € de plus » (faux) ; « la masse est multipliée par 3 : le prix est multiplié par
   3 » (vrai). ×2

**B. Proportionnel ou pas ? · Cours** (6-190, nœud « caractérisation »)

1. C4 Carte « Reconnaître la proportionnalité » : on vérifie que multiplier l'une multiplie l'autre par le même
   nombre ; ne le sont pas : l'âge et la taille, un prix avec une prise en charge ou un abonnement, un lot en
   promotion ; un seul contre-exemple suffit à dire « non ».
2. C5 Vrai ou faux, 3 var. : « quand l'une augmente, l'autre augmente : elles sont proportionnelles » (faux) ; « taxi
   : 3 € de prise en charge puis 2 € par km ; le prix est proportionnel à la distance » (faux) ; « dans un tableau de
   proportionnalité, on passe d'une ligne à l'autre en multipliant toujours par le même nombre » (vrai). ×2

**C. Proportionnel ou pas ? · Méthodes** (6-190, nœud « caractérisation »)

1. M1 « Pour savoir si ce tableau est un tableau de proportionnalité, que faire ? » (tableau tiré) choix simple :
   chercher par quel nombre on multiplie chaque nombre de la 1re ligne pour obtenir celui du dessous, et vérifier que
   c'est toujours le même (pièges : vérifier que les nombres augmentent ; vérifier que les écarts sont égaux ; ne
   regarder qu'une colonne). ×1
2. M2 « Pour montrer qu'une situation n'est pas une situation de proportionnalité, que suffit-il ? » choix simple :
   trouver un seul cas où l'une est multipliée par un nombre et l'autre non (pièges : montrer que ça marche pour deux
   cas ; essayer tous les cas ; montrer que les deux grandeurs n'augmentent pas). ×1

**D. Double, moitié, tiers, quart · Cours** (6-211, nœud « triple et tiers »)

1. C6 Carte « Double, triple, moitié, tiers… » : double, triple, quadruple = × 2, × 3, × 4 ; moitié, tiers, quart =
   ÷ 2, ÷ 3, ÷ 4 ; « 12 est le tiers de 36 », « 36 est le triple de 12 » ; « 4 fois plus » = × 4, « 4 fois moins » =
   ÷ 4.

**E. Tableau de proportionnalité · Cours** (6-192, nœud « Situations de proportionnalité »)

1. C7 Carte « Le tableau de proportionnalité » : une ligne par grandeur, avec son nom et son unité ; flèche « × 3 »
   d'une ligne à l'autre ; un nombre manquant se trouve par « 2 fois plus », « 3 fois moins » ou la valeur pour 1 ;
   écriture « prix(3 kg) = 6 € » ; tableau en exemple.
2. C8 Vrai ou faux, 3 var. : « on écrit le nom et l'unité de chaque grandeur » (vrai) ; « si on double un nombre de
   la 1re ligne, on double celui du dessous » (vrai) ; « si on ajoute 2 à un nombre de la 1re ligne, on ajoute 2 à
   celui du dessous » (faux). ×2

**F. Choisir une procédure · Cours** (6-191, nœud « Situations de proportionnalité »)

1. C9 Carte « Trois procédures » : linéarité × (3 fois plus de cahiers, 3 fois plus cher) ; linéarité + (le prix de
   5 = le prix de 2 + le prix de 3) ; retour à l'unité (le prix d'un cahier d'abord) ; choisir d'après les nombres ;
   garder les unités dans les calculs.
2. C10 Vrai ou faux, 3 var. : « connaissant le prix de 2 et de 3 cahiers, on trouve celui de 5 en ajoutant les deux
   prix » (vrai) ; « n cahiers coûtent P €, donc n + 2 cahiers coûtent P + 2 € » (faux, nombres tirés) ; « le retour
   à l'unité, c'est calculer d'abord la valeur pour 1 » (vrai). ×2

**G. Choisir une procédure · Méthodes** (6-191, nœud « Situations de proportionnalité »)

1. M3 « Quelle procédure est la plus simple ? » choix simple, 3 var., nombres tirés : 4 cahiers coûtent 6 €, prix de
   12 cahiers → multiplier par 3 ; prix de 3 et de 4 cahiers donnés, prix de 7 → additionner les deux prix ; 5
   cahiers coûtent 7,50 €, prix de 3 → passer par le prix d'un cahier (pièges : les deux autres procédures ; ajouter
   au prix la différence des nombres de cahiers). ×3
2. M4 « Retour à l'unité » : 3 étapes à ranger (calculer la valeur pour 1 en divisant ; la multiplier par la
   quantité voulue ; écrire la réponse avec son unité), contexte tiré (cahiers, farine, essence). ×1

**H. Échelle d'une carte · Cours** (6-193, nœud « Échelle d'une carte »)

1. C11 Carte « L'échelle d'un plan ou d'une carte » : « 1 cm représente 500 m » ; les longueurs sur la carte et les
   longueurs réelles sont proportionnelles ; réelle = longueur sur la carte × ce que représente 1 cm ; sur la carte =
   réelle ÷ ce que représente 1 cm ; même unité avant de diviser ; échelle graphique (figure).
2. C12 Vrai ou faux, 3 var. : « 1 cm représente a km : 3 cm représentent 3a km » (vrai, nombres tirés) ; « 1 cm
   représente 5 km : 10 km sont représentés par 50 cm » (faux) ; « sur une même carte, une route deux fois plus longue
   est tracée deux fois plus longue » (vrai). ×2

**I. Échelle d'une carte · Méthodes** (6-193, nœud « Échelle d'une carte »)

1. M5 « 1 cm représente N km. Pour trouver la longueur réelle (ou sur la carte), que faire ? » choix simple, 2 var. :
   multiplier / diviser par N (pièges : l'inverse ; ajouter N ; mesurer sur la carte), nombres tirés. ×2
2. M6 « 1 cm représente 2 km. Pour savoir quelle longueur sur la carte représente 500 m, que faire d'abord ? » choix
   simple : écrire 500 m en km (pièges : diviser 500 par 2 ; multiplier 500 par 2 ; c'est impossible), nombres tirés.
   ×1

Bilans : chaque neuf évaluable (cartes exclues) y entre une fois : partie 1 → C3, C5, M1, M2 ; partie 2 → C8, C10,
M3, M4 ; partie 3 → C12, M5, M6.

## Erreurs prévues des modèles publiés : phase 0 (proposée le 2026-12-14)

9 modèles repris, **16 variations** retenues sans erreur prévue (variations depuis 1). Chaque erreur a son message au
tutoiement et sa spec `incorrect` ; une erreur qui tombe sur la bonne réponse d'un tirage est ignorée par le juge
(parcourue par script sur les tirages). Ensuite : export, `update-published-questions.ts` en simulation, lancé par
David. 4b080eed et e0ccaf84 n'ont aucune variable déclarée : a, b, c tirés de 2 à 9 par défaut ; je ne les déclare
pas (le modèle tire déjà ce qu'il faut).

- **3838457d v1** (tableau rempli d'après l'énoncé, prix donnés dans l'ordre q2, q3, q1) : chaque case → le prix
  d'une autre ligne, pris dans l'ordre de l'énoncé ; le nombre de cahiers recopié ; le prix d'un cahier p.
- **3838457d v2** (coefficient p, masse m1 → prix m1·p) : le prix m1·p recopié ; l'écart m1·p − m1 (raisonnement
  additif) ; m2 − m1.
- **4b080eed v1** (a → ?, b → b·c ; réponse a·c) : a + (b·c − b) (raisonnement additif) ; c (le coefficient) ; b·c
  recopié.
- **4b080eed v3** (a → a·c, ? → b·c ; réponse b) : b·c − a·c + a (additif) ; b·c × c (multiplié au lieu de divisé) ;
  c.
- **7981dab0 v2** (« X est le tiers de ? ») : l'opération inverse (X ÷ 3 au lieu de X × 3 ; pour « le double »,
  X × 2 au lieu de X ÷ 2) ; X recopié.
- **d960edfb v2** (b battements par minute, en n minutes : b·n) : b + n ; b recopié.
- **d960edfb v3** (m kg coûtent t € : prix au kilo t ÷ m) : t × m ; t recopié ; t − m.
- **e0ccaf84 v2** (b objets coûtent a·b €, combien avec a·b·c € : b·c) : c ; a·c ; b + c.
- **e0ccaf84 v6** (a·b L en b h, a·b·c L en ? : b·c h) : c h ; a·c h.
- **52bf3fb9 v1** (1 cm → 10 cm, b cm sur la carte : b dm) : b × 10 dm (unité mal convertie) ; b + 10 cm ; b cm
  recopié.
- **52bf3fb9 v5** (1 cm → 1 km, b cm : b km) : b cm recopié ; 100 000 b km (conversion faite deux fois).
- **5e4e5e9d v1** (1 cm → 10 cm, réel b dm : b cm) : 10 b (sans diviser) ; b ÷ 10 (divisé sans convertir) ; 100 b.
- **5e4e5e9d v5** (1 cm → 1 km, réel b km : b cm) : 100 000 b ; b ÷ 100 000.
- **5343077e v1** (CM2, n croissants à P €, k·n croissants : k·P) : P × k·n (multiplié par le nombre de croissants) ;
  P + (k − 1)·n (additif) ; P + k.
- **5343077e v3** (CM2, q·h œufs → q·f g, (q + 1)·h œufs : (q + 1)·f) : q·f + h (additif) ; f ; q·f × (q + 1).
- **1dd68bdd v2** (CM1, n croissants à P €, k·n croissants : k·P) : P × k·n ; P + (k·n − n) ; P + k.

### Question posée à David

Les deux phases 0 (18 modèles neufs ; erreurs prévues de 16 variations de 9 modèles) : oui ? Recommandation : oui.

### Réponse de David (2026-12-14)

« oui » : les deux phases 0 validées telles quelles (18 modèles neufs ; erreurs prévues de 16 variations de 9
modèles — « 11 modèles » dans la phase 0 était une erreur de compte, la liste en a 9).

## Lot des modèles : écriture (2026-12-14)

- Worktree `../ubumaths-wt-series-6e-proportionnalite`, branche `feat/series-6e-proportionnalite`. Générateur
  `docs/wip/questions/series-6e-proportionnalite.py` → `scripts/questions/6e-series-proportionnalite/` : **18**
  modèles, `grades: ['6']`, brouillons, rangés sous « caractérisation », « triple et tiers », « Situations de
  proportionnalité », « Échelle d'une carte ».
- Vérifié : `question:specs` 18/18 importables, specs vertes, sans avertissement ; simulation contre la prod : 18 à
  créer, 0 déjà en base ; créés en base locale (copie dans le scratchpad) ; aperçu admin (`pnpm voir --compte admin
--chrome --port 5177`) de C1, C7, C11 (échelle graphique), M1 (tableau), M3 : 0 erreur de console.
- Ordre affiché des étapes de M4 (`ranger-attendus.ts`) : `['2', '0', '1']`.

## Erreurs prévues des modèles publiés : écriture (2026-12-14)

- Générateur `docs/wip/questions/series-6e-proportionnalite-erreurs.py`, instantané
  `scripts/questions/6e-series-proportionnalite-publies/` → `scripts/questions/6e-series-proportionnalite-erreurs/`
  (9 modèles, 19 cases, **48** erreurs prévues, 50 specs `incorrect` avec message), lot `proportionnalite-erreurs-6`.
- Vérifié : `question:specs` 9/9 vertes ; plus d'avertissement sur les variations retenues (ceux qui restent visent
  des variations hors séries) ; seuls `expectedErrors` et `testSpecs` changent (contrôle par script) ; simulation :
  9 cibles, specs neuves rouges sur la prod, vertes sur le fichier.

## Écritures en prod et rangement (2026-12-14)

- `create-questions --publier` lancé par David : 18 brouillons (e39bbc4f, 1843ccd9, 223de1d8, 73f8782c, e289a547,
  fdbadfda, 5465dec6, 2a8958d3, dabfc4a5, 6755bb84, 2a976308, 7ca80535, c1ff646a, 521bb830, d1aac3e8, 17eefe40,
  0875dd5f, c4c39f2c), ids écrits et commités ; vérifié en prod : brouillons, `grades {6}`, sans nœud.
- `migration-rangement.ts` → `20261214114035_questions_6e_series_proportionnalite_rangement_tags.sql` + fixture ;
  test `migrations-rangement-tags` vert avec (655), **rouge sans** (5 échecs ; fichier écarté puis remis par git).
  `security-auditor` : aucun finding (gabarit identique à celui des fractions, diff vide hors données ; les 18 ids
  en prod, brouillons sans nœud ni tag).
- Fichier des séries `scripts/series/chapitres/6-proportionnalite.json` (générateur
  `series-6e-proportionnalite-fichier.py`) : 19 séries, 100 questions ; simulation : 29 refus, tous « pas publié »
  (les 18 neufs, 11 fois de plus dans les bilans).

## Après le merge (2026-12-14)

- PR #4067 mergée (`pr:merger`, après une fusion de `main` : conflit dans le commentaire d'usage de
  `update-published-questions.ts`, les deux lots gardés). Worktree et branche retirés.
- `update-published-questions --lot proportionnalite-erreurs-6 --publier` lancé par David (depuis le worktree) : 9
  modifiés ; vérifié en prod : toujours publiés, specs 12/19/12/23/16/20/25/12/26.
- `migration list --linked` : 3 en attente, la nôtre et deux de la 2de (équations), toutes sur `main`.
- `db:migrate` de David : « à jour », une autre session les avait passées. Rangement vérifié en prod : 18 brouillons,
  nœuds et points attendus (6-189 à 6-193, 6-211).
- `publier-lot` simulé contre la prod : 18 brouillons passent le contrôle. Relecture demandée.

## Clôture (2026-12-14)

- `publier-lot --publier` (David) : 18/18 publiés.
- Essai local du fichier : 19 séries écrites, relance sans écriture ; page prof vue (`pnpm voir --ordi`) : Préparation,
  3 parties, bilans en fin de partie, tableau du prof, 0 erreur de console.
- `creer-series-chapitre --publier` (David) : 19 enregistrées, 19 rattachées, 0 publication (aucun chapitre lié).
  Vérifié en prod : 19 rattachements, 1 Préparation dans sa section, aucune série sans notion ni partie.
- #4071 (ids du fichier) mergée. Journal d'année : ch. 7 coché, ligne « Préparations à revoir » remplie ; rien à
  compléter dans les préparations de 3e et 2de.

## Journal

- 2026-12-14 : chapitre retrouvé, 6 points, 17 modèles de 6e et 4 de CM exportés et lus ; composition et page publiées.
- 2026-12-14 : composition validée par David ; phases 0 du lot et des erreurs prévues proposées.
- 2026-12-14 : phases 0 validées ; lot écrit (18 modèles) et erreurs prévues (48), specs vertes, essai local.
- 2026-12-14 : brouillons en prod, migration de rangement (rouge sans, vert avec, audit sans finding), fichier des séries, PR.
