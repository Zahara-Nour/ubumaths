# Chantier `series-5e-puissances` — séries « Je vérifie que j'ai compris », Carrés et cubes (5e)

## Reprendre ici

_Mis à jour le 2026-12-20, chantier clos, journal archivé._

- **État** : fini. 17 modèles neufs publiés, 3 publiés complétés (erreurs prévues), 14 séries en prod (13 typées + 1
  Préparation), fichier `scripts/series/chapitres/5-puissances.json` ; 3 cartes ajoutées aux Préparations de 4e.
- **Prochaine action** : aucune (chapitre suivant : `/series-chapitre 5`).
- **En attente de David** : rien.
- **Pièges** : modèle de chapitre sans chapitre de classe lié (0 publication tant qu'aucune classe n'est liée).
- **Worktree** : aucun.

---

Skill `series-chapitre`, niveau `5`, chapitre 10 du [journal d'année](../../wip/cinquieme-progress.md).

## Chapitre (prod, lecture seule, 2026-12-20)

- Modèle de chapitre **« Écrire un produit répété : carrés et cubes »**, `6d31ea5a-b58e-4d68-8347-31c41253108a`, grades `5`,
  `draft`, six sections dont « Préparation » (`0c5ca1af`). Chapitres de classe liés : **0**. Aucune série rattachée.
- 5 points reliés. Arbre (`curriculum_points.node_id`) : 5-028, 5-031 → « définition » (`9ab3a0d8`, sous Puissances : sens
  et écritures) ; 5-029 → « carrés » (`bb441284`, sous Entiers : multiplication) ; 5-030 → « puissances de 10 »
  (`ba16f838`, sous Puissances : sens et écritures) ; 5-032 → « Puissances : calculs » (`0440f40d`). Nœud commun de
  « définition » et « carrés » : « Nombres et calculs ». 5-033 (expression littérale avec un carré) est au ch. 11.
- BO : ni démonstration, ni algorithme, ni approfondissement. Automatismes : tables de multiplication, unités d’aire et
  de volume.

## Inventaire (prod, publiés, 2026-12-20)

Export dans le scratchpad, lu variation par variation ; `question:specs --file` sur 3fe98dd9, d9f2003b, 3107454a,
5edc1514 : code 0, specs vertes.

| Point | 5e (publiés)                                                         |
| ----- | -------------------------------------------------------------------- |
| 5-028 | 3107454a (calculer un carré, 1 à 15)                                 |
| 5-029 | be35cd63 (carrés de 0 à 12, erreurs prévues)                         |
| 5-030 | 7b08589b (10³, 2 var.)                                               |
| 5-031 | 5edc1514 (?² = 81)                                                   |
| 5-032 | 9d9b2301 (k × b² − c ; (a × b)² − c ; a² + b³ ; a + b × c² : 4 var.) |

**Aucun Cours ni Méthode de 5e.** En 4e (exposant quelconque) : 3fe98dd9 v0, v1 et d9f2003b v0, v1 (carré et cube,
bases entières, avec erreurs prévues), dfe8ca79 v1 (lire « au carré », « au cube ») ; le reste de la 4e (a⁰, négatifs,
exposants 4 et plus) est hors 5e.

**Erreurs prévues manquantes** (cases à saisie retenues) : 7b08589b v0 · 5edc1514 v0 · 9d9b2301 v0–v3.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-20)

Données : [`questions/series-5e-puissances-composition.py`](../../wip/questions/series-5e-puissances-composition.py) (totaux par
script). Page à cocher : https://claude.ai/artifact/FWfRhpWKAqBXGrMfPQDLwH.

| Partie                                   | Groupes (rangement) · types                                                                                                                                     | Séries | À écrire |
| ---------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ | -------- |
| 1. Carrés et cubes                       | Carré et cube d’un nombre C M A P (« définition ») · Les carrés de 0 à 12 C A P (« carrés ») · Bilan (14, « Nombres et calculs »)                               | 8      | 10       |
| 2. Calculer avec des carrés et des cubes | Calculer avec des carrés et des cubes C M A P · Bilan (8) ; « Puissances : calculs »                                                                            | 5      | 7        |
| Préparation                              | Multiplier et calculer une aire avant la 5e : 50a9d91c ×2, 7caa084f (v6, v9, v11), 819df2a9 v0 (CM), 1cc0d48a (carte), 6243c462 (v0, v1, CM2), 650dcfc6 v3 (6e) | 1      | 0        |

13 séries typées + 1 de Préparation, **70 questions + 3 cartes** dans le bloc (compte du script) ; Préparation 6
questions + 1 carte. **17 modèles à écrire** (`grades: ['5']`) : 3 cartes, 3 vrai/faux, 4 Méthodes, 3 Applications,
4 Problèmes. Empruntés à la 4e dans le bloc : 3fe98dd9 v0, v1 ; d9f2003b v0, v1 ; dfe8ca79 v1.

Écartés : 3107454a (doublon de be35cd63) ; 4e hors carré et cube ; 9f660581, 745b874b (carré d’un négatif : 4e) ;
e1f18ff5, 027d1e21, 7410800b (littéral : ch. 11) ; 0761124d (volume : ch. 15) ; aire du carré de 6e (P2 et la
Préparation la couvrent).

### Questions posées à David

1. Découpage et composition : oui ? Recommandation : oui.
2. Préparation, `niveauxPreparation: ["6", "CM2", "CM1"]`, et `niveauxAcceptes: ["4"]` pour les emprunts du bloc ?
   Recommandation : oui.
3. Erreurs prévues des 3 publiés de 5e repris (7b08589b, 5edc1514, 9d9b2301) dans ce chantier ? Recommandation : oui.
4. Bilan de la partie 1 à 14 questions (deux groupes, une question par geste) : le garder entier ? Recommandation : oui.

### Réponse de David (2026-12-20)

« je valide », en réponse au message qui donnait une recommandation pour chacune des quatre questions (lu comme aux
chapitres précédents) : composition validée ; **2. oui** (`niveauxPreparation: ["6", "CM2", "CM1"]`,
`niveauxAcceptes: ["4"]`) ; **3. oui** (erreurs prévues de 7b08589b, 5edc1514, 9d9b2301) ; **4. oui** (bilan de la
partie 1 à 14 questions).

## Lot des modèles : phase 0 (proposée le 2026-12-20)

17 modèles neufs, en brouillon, `grades: ['5']`, un point de 5e par modèle, rangement = nœud du point (lu en prod :
5-028 et 5-031 sur « définition » ; 5-029 sur « carrés » ; 5-032 sur « Puissances : calculs »). Formes : **Cours** =
3 cartes (`courseCard`, chacune un modèle à part) et 3 vrai/faux, `intent: course` ; **Méthodes** = choix **simple**
sans calcul ou étapes à ranger, `intent: method` ; Applications et Problèmes à saisie (P4 à choix). Chaque variation a un
coup de pouce et une correction en étapes (sans « 1. » en tête). Énoncés selon
[enonces-redaction.md](../../pratiques/enonces-redaction.md) : formule seule avec sa case et consigne commune en
`exerciseInstruction` (`Calcule.`, `Complète.`) pour A1, A2, A3 ; phrase à trou pour les problèmes ; `$$…$$` seulement
seule ou en fin de phrase. Titres grepés en prod le 2026-12-20 : aucun pris. Erreurs prévues : trois par case à saisie,
vérifiées par script sur tous les tirages (aucune n’égale la bonne réponse ni une autre erreur de la case ; garde
`{{if}}` vers une autre vraie erreur sinon) ; les choix n’en reçoivent pas, le piège de chaque option va dans la
correction. Question d’accès : personne ne lit rien de neuf (brouillons, visibles des seuls admin et prof).

**A. Carré et cube d’un nombre** (« définition »)

1. C1 « Carte : carré et cube d’un nombre » : a² = a × a, « a au carré », aire du carré de côté a ; a³ = a × a × a,
   « a au cube », volume du cube d’arête a ; 10³ = 1 000 ; 3² n’est pas 3 × 2. (5-028)
2. C2 « Cours : vrai ou faux sur le carré et le cube », 4 var., nombres tirés : a² = 2 × a (faux) ; a³ = a × a × a
   (vrai) ; 10³ = 30 (faux) ; 1² = 2 (faux). (5-028)
3. M1 « Méthode : calculer un carré ou un cube », choix simple, 2 var. (a³ ; a²) : le produit de 3 (2) facteurs égaux à
   a ; pièges : a × 3, a + a + a, 3 × 3 × … × 3 (a facteurs). (5-028)
4. M2 « Méthode : écrire un nombre comme un carré ou un cube », choix simple, 2 var. (n = ?³ ; n = ?²) : chercher le
   nombre qui, multiplié 3 (2) fois par lui-même, donne n ; pièges : n ÷ 3 (n ÷ 2), n − 3, prendre le chiffre des
   unités. (5-031)
5. A1 « Calculer le cube d’un nombre », `Calcule.`, `$$a^3 = ?$$`, 2 var. : a de 2 à 6 (erreurs : 3 × a, a², a⁴ ;
   garde pour a = 3, où 3 × a = a²) ; 0,a avec a de 1 à 5 (erreurs : 0,a × 3, la virgule mal placée « 0,(a³) », le
   carré 0,0(a²)). (5-028)
6. A2 « Écrire un nombre comme un carré ou un cube », `Complète.`, 3 var. : `$$n = ?^3$$`, n = 8, 27, 64, 125 ou
   1 000 (erreurs : 3, l’exposant ; n ÷ 3 ; le nombre dont le carré est n, 64 → 8 ; gardes quand l’une n’existe pas) ;
   `$$n = a^?$$`, n = a² ou a³ (erreurs : l’autre exposant ; n ÷ a ; a) ; `$$100 = 10^?$$` ou `1\,000` (erreurs : le
   nombre de chiffres ; le nombre de zéros + 1 ; l’autre exposant, gardé). (5-031)
7. P1 « Problème : un cube de petits cubes », saisie, 2 var. : grand cube de n petits cubes par arête (n de 2 à 5),
   figure `cubes`, « Il faut ? petits cubes. » (erreurs : n², une seule couche ; 3 × n ; 6 × n ; garde pour n = 3) ;
   boîte cubique de 10 cm d’arête remplie de cubes de 1 cm (erreurs : 30 ; 100, une couche ; 60). (5-028)

**B. Les carrés de 0 à 12** (« carrés »)

8. C3 « Carte : les carrés de 0 à 12 » : le tableau des carrés 0, 1, 4, …, 144 ; un carré de n carreaux de côté en a n².
   (5-029)
9. C4 « Cours : vrai ou faux sur les carrés de 0 à 12 », 4 var. : 7² = 49 (vrai) ; 12² = 124 (faux) ; a² = 2 × a,
   nombre tiré (faux) ; 11² = 121 (vrai). (5-029)
10. P2 « Problème : un carré de carreaux », saisie, 2 var. : sol carré de n carreaux de côté (n de 5 à 12), nombre de
    carreaux (erreurs : 4 × n, le tour ; 2 × n ; 4 × n − 4) ; potager carré de a² m² (a de 5 à 12), côté (erreurs :
    aire ÷ 2, aire ÷ 4, aire). (5-029)

**C. Calculer avec des carrés et des cubes** (« Puissances : calculs »)

11. C5 « Carte : calculer avec des carrés et des cubes » : d’abord les parenthèses, puis les carrés et les cubes, puis
    × et ÷, puis + et − ; 2 × 3² = 18, (2 × 3)² = 36, 2 + 3² = 11. (5-032)
12. C6 « Cours : vrai ou faux sur les calculs avec des carrés et des cubes », 4 var. : k × a² = (k × a)², nombres tirés
    (faux) ; (a + b)² = a² + b² (faux) ; 3² + 4² = 5² (vrai) ; 10³ + 1 = 1 001 (vrai). (5-032)
13. M3 « Méthode : par où commencer un calcul avec un carré ou un cube », choix simple, 3 var. (k × a² ; a + b × c² ;
    (a + b)²) ; pièges : de gauche à droite, la multiplication, l’addition. (5-032)
14. M4 « Méthode : les étapes d’un calcul avec un cube », 3 étapes à ranger pour a + b × c³ (calculer c³ ; multiplier
    par b ; ajouter a), nombres tirés. (5-032)
15. A3 « Calculer une somme ou une différence de carrés et de cubes », `Calcule.`, 3 var. : a² + b² (erreurs : (a + b)²,
    2 × a + 2 × b, a² + b) ; (a + b)², a + b ≤ 12 (erreurs : a² + b², 2 × (a + b), a + b²) ; a³ − b², a³ > b² (erreurs :
    3 × a − 2 × b, a² − b², a³ − 2 × b). (5-032)
16. P3 « Problème : carrés et cubes en situation », saisie, 3 var. : cadre carré, grand côté c, trou carré de côté d
    (c² − d² ; erreurs (c − d)², 4 × c − 4 × d, c²) ; deux grands cubes de a et b petits cubes par arête (a³ + b³ ;
    erreurs (a + b)³, 3 × a + 3 × b, a² + b²) ; terrasse de 3 dalles carrées de c dm de côté, aire en dm² (3 × c² ;
    erreurs (3 × c)², 3 × 2 × c, c² + 3). (5-032)
17. P4 « Problème : quelle expression donne l’aire ? », choix simple, 2 var. : deux carrés de côtés a et b côte à côte
    (a² + b² ; pièges (a + b)², 2 × a + 2 × b, a × b) ; carré de côté c dont on double le côté ((2 × c)² ; pièges
    2 × c², c² + 2, 2 × c). (5-032)

**Erreurs prévues des publiés repris** (`export-question-templates.ts`, puis `update-published-questions.ts` lancé par
David) :

- 7b08589b v0 (10³) : 30 ; 100 ; 10 000.
- 5edc1514 v0 (?² = n) : n ÷ 2 ; n (recopié) ; n ÷ 4 (gardes : n = 4, 16).
- 9d9b2301 v0 (a × b² − c) : (a × b)² − c ; a × b × 2 − c ; a × b² + c. v1 ((a × b)² − c) : a × b² − c ;
  2 × a × b − c ; a² × b − c. v2 (a² + b³) : 2 × a + 3 × b ; a² + b² ; a³ + b². v3 (a + b × c²) : (a + b) × c² ;
  a + b × 2 × c ; (a + b × c)².

### Question posée à David

Phase 0 du lot : oui ? Recommandation : oui.

**Réponse de David (2026-12-20)** : « oui ». Phase 0 du lot validée.

## Lot écrit (2026-12-20)

- Worktree `../ubumaths-wt-series-5e-puissances`, branche `feat/series-5e-puissances` (journal tenu sur la branche :
  le dépôt principal est occupé par une autre session).
- Générateur [questions/series-5e-puissances.py](../../wip/questions/series-5e-puissances.py) : 17 modèles dans
  `scripts/questions/5e-series-puissances/`, 17/17 `question:specs` en code 0, sans avertissement ; 197 tirages des
  saisies vérifiés (aucune erreur sur la bonne réponse, aucune paire d’erreurs d’une case égale).
- Erreurs des publiés : [questions/series-5e-puissances-erreurs.py](../../wip/questions/series-5e-puissances-erreurs.py),
  instantané `5e-series-puissances-publies/`, sortie `5e-series-puissances-erreurs/`, lot `puissances-erreurs-5`
  d’`update-published-questions.ts`. 826 tirages vérifiés ; 3/3 en code 0. Contrôle par script : seuls
  `expectedErrors` et les specs ajoutées changent. Simulation contre la prod : specs rouges sur le contenu actuel
  (7/10, 5/11, 11/31), vertes sur les fichiers.
- Simulation `create-questions` contre la prod : 17 à créer, 0 déjà en base. Essai local (copie dans le scratchpad) :
  17 brouillons. Aperçu admin (`pnpm voir`) : P1 et sa figure de 4 × 4 × 4 cubes, A2 « 64 = ?³ », carte C1, étapes
  M4, choix P4 ; 0 erreur de console.

### Écarts à la phase 0 (à valider)

1. A1 v0 : la garde de a = 3 (3 × a = a²) se replie sur « a × a + a » (12).
2. A2 v0 (n = ?³) : n ÷ 3 et « le nombre dont le carré est n » n’existent que pour 27 et 64. Erreurs par tirage :
   8 → 3, 4 (n ÷ 2), 8 (recopié) ; 27 → 9 (n ÷ 3), 27 (recopié), 81 (3 × n) ; 64 → 3, 8 (carré), 32 (n ÷ 2) ;
   125 → 3, 125 (recopié), 375 (3 × n). 1 000 n’y est pas (il est dans la variation 10^?).
3. A2 v1 (n = a^?) : « n ÷ a » devient « n recopié » (pour le carré, n ÷ a = a, déjà une erreur).
4. A2 v2 (100 ou 1 000 = 10^?) : « nombre de chiffres » et « nombre de zéros + 1 » sont le même nombre, et pour 100
   l’autre exposant aussi. Erreurs : nombre de chiffres, 10 (la base), et 2 (autre exposant) pour 1 000 ou 50
   (100 ÷ 2) pour 100.
5. P1 v0 : la garde de n = 3 (3 × n = n²) se replie sur « les carrés des 6 faces » (6 × n² = 54).
6. M2 v0 (cube) : 64 et 125 écartés, leur chiffre des unités étant la réponse (4, 5) ; tirages 8, 27, 343, 512.
7. 5edc1514 : les gardes (a = 1, 2, 4) se replient sur « n × 2 ».
8. 9d9b2301 : gardes de plus que la phase 0, toutes vers de vraies erreurs : v0 « a × b − c » (b = 2) et
   « a + b² − c » quand (a × b)² − c = a × b² + c ; v1 « (a × b)² + c » (a = b), « a × b − c » (b = 2),
   « a² + b² − c » (a = b = 2) ; v2 « a² × b³ » (a = b, et 2 × 3 : 2a + 3b = a² + b²) ; v3 « a + (b × c)² »
   (c = 2), « a + b + c² » quand celle-ci égale (a + b) × c².
9. 7b08589b v1 (10 × 10 × 10) reste sans erreur prévue : la série ne prend que la variation 0 (avertissement de
   `question:specs` gardé pour cette raison).

Question à David : ces écarts, oui ? Recommandation : oui.

**Réponse de David (2026-12-20)** : « oui ». Écarts du lot validés.

## Brouillons et rangement (2026-12-20)

- PR #4369 (lot) mergée, après fusion de `main` (conflit dans la liste des lots d’`update-published-questions.ts` :
  `calcul-litteral-erreurs-4` et `puissances-erreurs-5` gardés tous deux ; simulation du lot refaite, juste).
- `create-questions --publier` par David depuis le worktree `series-5e-puissances-rangement` : 17 brouillons créés en
  prod, ids écrits dans les fichiers de la branche.
- Migration `20261220182400_questions_5_series_puissances_rangement_tags.sql` (17 modèles : 7 « définition », 3
  « carrés », 7 « Puissances : calculs ») et sa fixture ; `migrations-rangement-tags.test.ts` vert.
- `db:migrate` par David : rangement vérifié en prod (7 « définition », 3 « carrés », 7 « Puissances : calculs »,
  17 tags) ; `update-published-questions --lot puissances-erreurs-5 --publier` par David : 3 modifiés.

## Fin (2026-12-20)

- Relecture : « je valide » (David). `publier-lot --publier` par David : 17/17 publiés (statut relu en prod).
- Fichier des séries (`questions/series-5e-puissances-fichier.py`) : 14 séries, 80 items (70 questions + 3 cartes dans
  le bloc, Préparation 7). Simulation contre la prod : 14 prêtes, 0 refus, 0 chapitre de classe lié.
- Essai local (modèle « Carrés et cubes 5e (essai) » `5e5e0000-…-0091`, chapitre `…-0092` de 6B West Bay,
  Préparation `…-0093` ; 17 brouillons locaux publiés en SQL ; carte de 6e `1cc0d48a` absente en local, ôtée de la
  copie) : 14 enregistrées, rattachées, publiées ; relance : 0 écrit ; capture prof : 0 erreur de console, parties,
  groupes et bilans en place.
- `creer-series-chapitre --publier` par David : 14 enregistrées, 14 rattachées, 0 publication. Vérifié en prod : 14
  séries rattachées, 13 typées avec notion et partie, 1 en Préparation.
- Préparations des niveaux suivants : 4e ch. 5 (Puissances) et ch. 7 (Pythagore) attendaient des Cours de 5e. Avec le
  « oui » de David : `ed1ad4f9` et `08c5fddb` en tête de « Carrés et cubes de 5e », `f3f33732` en n° 3 de « Carrés, aire
  du carré et arrondis » ; écrit par David (`--publier`), vérifié en prod. 3e : rien (« Racine carrée » déjà faite).
