# Chantier `series-3e-fonctions-lineaires` — séries « Je vérifie que j'ai compris », Fonctions linéaires (3e)

## Reprendre ici

_Mis à jour le 2026-12-14, chantier clos._

- **État** : ✅ clos — 18 séries en prod (16 du bloc + 2 de Préparation), rattachées au modèle (0 chapitre de classe
  lié), fichier `scripts/series/chapitres/3-fonctions-lineaires.json` (#4072) ; Préparations complétées (#4075) ·
  **Prochaine action** : aucune · **En attente de David** : rien · **Pièges en cours** : aucun · **Worktree /
  branche** : aucun.

---

## Chapitre (prod, lecture seule, 2026-12-14)

- Modèle de chapitre **« Modéliser la proportionnalité : les fonctions linéaires »**,
  `71427326-b72f-4693-9f11-c5a1740d8049`, grades `3`, `draft`, 6 sections. Chapitres de classe liés : **0**. Aucune
  série.
- 10 points reliés :
  - nœud « fonction linéaire » (`144df13a`, Fonctions › Fonctions affines) : **3-041** (reconnaître : expression,
    droite par l'origine), **3-064** (image), **3-042** (résoudre graphiquement f(x) = k), **3-065** (f(x) ⩽ k),
    **3-043** (fonctions linéaires et proportionnalité) ;
  - nœud « caractérisation » (`026bc8f6`, Proportionnalité › Situations de proportionnalité) : **3-037** (droite de
    proportionnalité et Thalès) ;
  - nœud « variations en pourcentage » (`4eb20dcf`, Proportionnalité › Évolutions) : **3-036**, **3-063** (traduire
    une augmentation, une diminution), **3-068**, **3-069** (automatismes : augmenter, diminuer sans coefficient).
- « fonction linéaire » (racine Fonctions) et les deux autres (racine Proportionnalité) n'ont **aucun nœud commun** :
  deux parties, un bilan chacune (bilan 2 : nœud « Proportionnalité », `57453fce`).
- Prolongement du BO : « méthode de simple fausse position (pour les problèmes du type y = ax) ».

## Inventaire (prod, publiés, 2026-12-14)

3e sur les points : `0612be84` (reconnaître une fonction linéaire, 4 var.), `81dda1bd` (image, 4), `45247528`
(linéaire et proportionnalité, 7), `eb04ebf7` (f(x) = k graphique, 2), `77500c81` (f(x) ⩽ k graphique, 2), `19889310`
(proportionnalité, graphique et Thalès, 2), `290dcf6f` (augmentation sans coefficient, 4), `24f7a007` (diminution, 4),
`ccb51039` (augmentation et coefficient, 4e-3e, 8), `76f5f143` (diminution et coefficient, 4e-3e, 7). Voisins lus :
`d727be44` (coefficient multiplicateur, 4e), proportionnalité de 5e et 4e (`570a6e6b`, `ae7a332e`, `44a3062b`,
`40a9edf0`), pourcentages de 5e et 4e (`4f599434`, `ef08a256`), pourcentages de 2de (niveau suivant, non repris),
coefficient directeur et tracé de fonction affine (`0d0e88f5`, `b9771108`, `b213f446` : chapitre 10). Aucun Cours ni
Méthode de 3e ; pas de tracé ni de lecture du coefficient pour une fonction linéaire.

`ae7a332e` (Préparation) n'a pas de point (sans conséquence pour une série ; signalé par la page à cocher).

Sans erreur prévue sur les variations retenues (`pnpm question:specs --template`, numéros depuis 0) : `81dda1bd` (0 à
3), `45247528` (0 à 3), `eb04ebf7` (0, 1), `77500c81` (0, 1), `19889310` (1), `290dcf6f` (0 à 3), `24f7a007` (0 à 3),
`ccb51039` (0 à 2), `76f5f143` (0 à 2) ; Préparation `d727be44` (0, 1), `ae7a332e` (0), `44a3062b` (0 à 3), `570a6e6b`
(0, 1), `4f599434` (1), `ef08a256` (0 à 2) → complétés dans le lot.

## Découpage et composition (validations 1 et 2, proposées le 2026-12-14)

Données : [`questions/series-3e-fonctions-lineaires-composition.py`](../../wip/questions/series-3e-fonctions-lineaires-composition.py)
(`--total` : 89 questions dans le bloc, plus 2 cartes ; 8 en Préparation).
Page unique : https://claude.ai/artifact/AmraZcpA3QUfk3rpsfUU7H (découpage et composition en tête, puis les 17 modèles
publiés retenus).

| Partie                           | Groupe                          | Notion                    | Types                                       |
| -------------------------------- | ------------------------------- | ------------------------- | ------------------------------------------- |
| Fonctions linéaires              | Définition et image             | fonction linéaire         | Cours · Applications                        |
| Fonctions linéaires              | Coefficient et proportionnalité | fonction linéaire         | Méthodes · Applications · Problèmes         |
| Fonctions linéaires              | Représentation graphique        | fonction linéaire         | Cours · Méthodes · Applications             |
| Fonctions linéaires              | —                               | fonction linéaire         | Bilan (15 q.)                               |
| Fonctions linéaires              | Pour aller plus loin            | fonction linéaire         | Problèmes (fausse position, hors bilan)     |
| Proportionnalité et pourcentages | Proportionnalité et Thalès      | caractérisation           | Applications (2 q.)                         |
| Proportionnalité et pourcentages | Pourcentages                    | variations en pourcentage | Cours · Méthodes · Applications · Problèmes |
| Proportionnalité et pourcentages | —                               | Proportionnalité          | Bilan (9 q.)                                |

16 séries du bloc ; **14 modèles à écrire** (`grades: ['3']`) : 2 cartes (fonction linéaire ; augmenter ou diminuer de
t %), 3 vrai/faux, 5 Méthodes, 1 tracé (T1), 1 lecture du coefficient (A1), 1 Problème (image et antécédent en
contexte), 1 fausse position. Préparation : « Reconnaître et utiliser la proportionnalité » (5 q., 5e et 4e),
« Pourcentages » (3 q., 5e et 4e).

### Questions posées à David

1. Deux parties (Fonctions linéaires ; Proportionnalité et pourcentages), un bilan chacune, puisque l'arbre n'a pas de
   nœud commun ? Recommandation : oui.
2. Série « Proportionnalité et Thalès » de 2 questions seulement (`19889310`) ? Recommandation : oui (pas de minimum).
3. Série « Pour aller plus loin » sur la fausse position (F1, 2 var.), hors bilan ? Recommandation : oui.
4. Modèle de 4e dans les séries (`d727be44`, Cours) et Préparation de 4e et 5e : `niveauxAcceptes` = `["4"]`,
   `niveauxPreparation` = `["4", "5"]` ? Recommandation : oui.

### Réponse de David (2026-12-14)

« oui », en réponse au message qui reprenait la page et les quatre recommandations : **1. oui** (deux parties, un bilan
chacune) ; **2. oui** (« Proportionnalité et Thalès », 2 questions) ; **3. oui** (« Pour aller plus loin » sur la fausse
position, hors bilan) ; **4. oui** (`niveauxAcceptes` = `["4"]`, `niveauxPreparation` = `["4", "5"]`).

## Lot des modèles : phase 0 (proposée le 2026-12-14)

14 modèles neufs, en brouillon, `grades: ['3']`, un point de 3e par modèle, titres distincts des modèles de la prod.
Cartes = modèles à part (`courseCard`, non évaluables) ; vrai/faux et Méthodes = choix **simple** ou étapes à ranger,
sans calcul (le piège de chaque option va dans la correction : une case à choix ne porte pas d'erreur prévue) ; cases
= nombre ou expression, **3 erreurs prévues par case** (vraies erreurs d'élèves, avec leur message). Chaque variation a
un coup de pouce. Droites par le bloc ` ```courbe ` (grille au pas 1, de −5 à 5) ; tracé par `tracer:` (comme
`b213f446`). Question d'accès : personne ne lit rien de neuf (brouillons, visibles des seuls admin et prof). Rangement
= nœud du point (3-041, 3-042, 3-043, 3-065 → « fonction linéaire » ; 3-036, 3-063 → « variations en pourcentage »).

**A. Définition et image** (3-041)

1. C1 Carte « La fonction linéaire » : f(x) = ax, a est le coefficient ; notation x ↦ ax ; l'image d'un nombre : le
   multiplier par a ; un tableau de valeurs est un tableau de proportionnalité de coefficient a ; f(0) = 0 ;
   représentation : une droite qui passe par l'origine et par le point (1 ; a) ; exemple f(x) = 3x : f(2) = 6,
   f(−1) = −3.
2. C2 Vrai ou faux, 4 var. : f(x) = x/4 est linéaire (vrai, a = 1/4) ; f(x) = 2x + 1 est linéaire (faux) ; f(x) = x²
   est linéaire (faux) ; l'image de 0 par une fonction linéaire est toujours 0 (vrai).

**B. Coefficient et proportionnalité** (3-043)

3. M1 « f est linéaire et f(4) = 12. Pour trouver a… », choix simple, 2 var. (f(n) donné ; tableau de valeurs à deux
   colonnes) : diviser f(4) par 4 ; pièges : 12 × 4, 12 − 4, 4 ÷ 12.
4. M2 « f(x) = ax, a connu. Quel nombre a pour image k ? », choix simple, 2 var. (a = 5, k = 30 ; a = −3, k = 12) :
   diviser k par a ; pièges : k × a (c'est l'image de k), k − a, « on ne peut pas savoir ».
5. P1 Grandeur proportionnelle à une autre, deux cases (image, puis antécédent), 2 var. : robinet de d L par minute
   (d tiré, 8 à 15), volume en m minutes, durée pour V litres ; impression à 0,15 € (0,12 ; 0,20) la page, prix de
   n pages, nombre de pages pour p €. Erreurs, case 1 : d + m (somme) ; d ÷ m ; v2 : le produit sans la virgule
   (15 × n). Case 2 : V × d (l'image de V) ; V − d ; d ÷ V.

**C. Représentation graphique** (3-041, 3-042, 3-065, 3-043)

6. C3 Vrai ou faux, 3 var. (3-041) : la droite d'une fonction linéaire passe par l'origine (vrai) ; la droite de
   f(x) = ax passe par le point (1 ; a) (vrai) ; la droite de f(x) = −2x monte de gauche à droite (faux).
7. M3 « Pour tracer la droite de f(x) = 3x (f(x) = 2/3 x), quels points placer ? », choix simple, 2 var. (3-041) :
   l'origine et (1 ; 3) (l'origine et (3 ; 2)) ; pièges : (0 ; 3), (3 ; 1), (1 ; 0) (v2 : (2 ; 3), (0 ; 2/3)).
8. M4 Résoudre graphiquement, 2 var. : f(x) = 6 (3-042), 3 étapes à ranger (repérer 6 sur l'axe des ordonnées ;
   horizontale jusqu'à la droite ; lire l'abscisse du point) ; f(x) ⩽ 6 (3-065), choix simple : les abscisses des
   points de la droite situés sous l'horizontale y = 6 ou sur elle ; pièges : au-dessus, les ordonnées, la seule
   abscisse du point d'intersection.
9. T1 Tracer la droite d'une fonction linéaire, placer deux points (3-041), 2 var. : a entier (2, 3, −1, −2, −3) ;
   a fraction (1/2, −1/2, 2/3, −2/3, 3/2). Pas de case à écriture : pas d'erreur prévue (comme `b213f446`).
10. A1 Lire le coefficient d'une fonction linéaire sur sa droite (3-043), 2 var. : a entier (±1 à ±3) ; a fraction
    (±1/2, ±1/3, ±2/3, ±3/2), points de la grille marqués. Erreurs : l'inverse 1/a ; le signe oublié (−a) ; v1 :
    l'ordonnée d'un autre point de la droite que (1 ; a) ; v2 : le numérateur seul.

**D. Pour aller plus loin** (3-043)

11. F1 Méthode de simple fausse position, trois cases, 2 var. : « un nombre augmenté de son quart donne 5k ; on
    essaie 4 : 4 + 1 = ? ; 5k = ? × 5 ; le nombre est ? » (v2 : son tiers, essai 3 → 4) ; k tiré de 3 à 12. Erreurs,
    case 1 : 1 (le quart seul) ; 4 (l'essai recopié) ; 8 (4 + 4). Case 2 : 5k − 5 ; 5k × 5 ; k + 5 si différent.
    Case 3 : 5k (le facteur appliqué au résultat de l'essai) ; k + 4 ; k (le facteur recopié). (5k − k vaut toujours
    la bonne réponse : écarté.)

**E. Pourcentages** (3-036, 3-063)

12. C4 Carte « Augmenter ou diminuer de t % » (3-036) : augmenter de t %, c'est ajouter t % de la valeur, ou
    multiplier par 1 + t/100 ; diminuer de t %, retrancher t %, ou multiplier par 1 − t/100 ; 120 € augmenté de
    20 % : 120 + 24 = 144 = 120 × 1,2 ; diminué de 20 % : 120 − 24 = 96 = 120 × 0,8 ; coefficient > 1 : hausse,
    < 1 : baisse ; appliquer une hausse de t %, c'est appliquer la fonction linéaire x ↦ (1 + t/100)x.
13. C5 Vrai ou faux, 4 var. (3-063) : multiplier par 0,8, c'est diminuer de 80 % (faux) ; multiplier par 1,05, c'est
    augmenter de 5 % (vrai) ; augmenter de 100 %, c'est doubler (vrai) ; multiplier par 1,5, c'est augmenter de
    1,5 % (faux).
14. M5 « Quel calcul ? », choix simple, 3 var. (3-036) : hausse de 15 % → × 1,15 (pièges × 0,15, + 15, × 15) ; baisse
    de 15 % → × 0,85 (pièges × 0,15, × 1,15, − 15) ; « le prix passe de 80 € à 92 € : de quel pourcentage a-t-il
    augmenté ? » → 92 ÷ 80 = 1,15, donc 15 % (pièges : 92 − 80, donc 12 % ; 80 ÷ 92 ; 92 %).

**F. Modèles publiés à compléter** (erreurs prévues seulement, `export-question-templates.ts` puis
`update-published-questions.ts` lancé par David ; numéros depuis 0) :

- `81dda1bd` (0 à 3) : a + n (somme) ; le signe du produit oublié ; v2 : k × n (la moitié oubliée).
- `45247528` (0 à 3) : v0, v1 : l'inverse n ÷ f(n) ; f(n) − n ; f(n) × n ; v2, v3 : le prix ou la vitesse sans x
  (constante) ; x ÷ k ; x + k.
- `eb04ebf7` (0, 1) : l'image m × k au lieu de l'antécédent ; −z (signe) ; k recopié.
- `77500c81` (0, 1) : le sens de l'inégalité inversé (v1, a < 0, surtout) ; k recopié au lieu de z ; inégalité stricte
  et large confondues.
- `19889310` (1) : q × r (sans diviser par p) ; p × r ÷ q (rapport inversé) ; q + (r − p).
- `290dcf6f`, `24f7a007` (0 à 3) : a + b (le pourcentage ajouté comme un nombre) ; le montant de la hausse (baisse)
  seul ; le sens inversé (baisse au lieu de hausse).
- `ccb51039` (0 à 2) : v0 : t/100 ; 1 + t ; v1 : P × t/100 ; P + t ; P × (1 − t/100) ; v2 : K (le coefficient × 100) ;
  x (recopié) ; K/100 − 1 écrit en décimal.
- `76f5f143` (0 à 2) : v0 : t/100 ; 1 + t/100 ; v1 : P × t/100 ; P − t ; P × (1 + t/100) ; v2 : K ; x ; 1 − x en
  décimal.
- Préparation `d727be44` (0, 1) : b − a ; a ÷ b ; b ÷ a × 100.
- Préparation `ae7a332e` (0) : le coefficient inversé ; la différence ; le premier nombre de la deuxième ligne.
- Préparation `44a3062b` (0 à 3) : produit en croix mal placé (a × b ÷ c) ; l'écart ajouté (additivité) ; le nombre
  recopié de la même ligne.
- Préparation `570a6e6b` (0, 1, trois cases) : le quotient inversé (nombre ÷ prix) ; la différence ; le quotient de
  la colonne voisine.
- Préparation `4f599434` (1) : t × c ; c ÷ t ; c ÷ 100.
- Préparation `ef08a256` (0 à 2, deux cases) : réduction : le pourcentage pris pour un montant ; x ÷ taux ; prix payé :
  x + réduction ; la réduction recopiée ; x − taux.

Une erreur qui peut valoir la bonne réponse pour un tirage est écartée par une condition ou retirée (comme aux chapitres
5 et 6). Un agent `pedagogy-expert` par partie pour les 15 publiés ; contrôle par script que seuls `expectedErrors` et
les specs ajoutées changent.

## Lot écrit (2026-12-14)

- Générateurs : `questions/series-3e-fonctions-lineaires.py` → 14 modèles
  dans `scripts/questions/3-series-fonctions-lineaires/` ; `questions/series-3e-fonctions-lineaires-publies-1.py`
  (5 publiés de la partie 1) et `…-publies-2.py` (10 publiés des pourcentages et de la Préparation), deux agents
  `pedagogy-expert` → `scripts/questions/3-series-fonctions-lineaires-publies/`. Contrôle contre l'export : seuls
  `expectedErrors` et `testSpecs` changent.
- `question:specs` : 29 importables. Seul `4f599434` garde l'avertissement sur ses variations 0 et 2, hors des
  séries (seule la 1 est retenue). Simulation contre la prod : 14 à créer, 0 homonyme ;
  `update-published-questions --lot fonctions-lineaires-erreurs-3` : 15 cibles prêtes (preuves rouges sur le contenu
  actuel, attendues).
- **Aucune erreur ne vaut la bonne réponse sur un tirage** : les générateurs des publiés énumèrent tous les tirages
  et refusent toute coïncidence. Là où aucune autre vraie erreur n'existe (coefficient 1, pente 1, a = 100…),
  l'erreur bascule par `{{if:…}}` sur la valeur d'une erreur écrite avant elle (doublon déclaré, le premier
  message, vrai, s'affiche) ; la liste est dans la docstring de chaque générateur.
- Base locale : 14 brouillons (copie) ; aperçu admin (`pnpm voir`, iPhone) de P1, T1, A1, F1, C1 : énoncés, repère du
  tracé, cases rendus, 0 erreur de console.
- **Écarts à la phase 0** :
  - A1 v0 : a ∈ {±2, ±3} (±1 retiré : 1/a y vaut a).
  - P1 v1 : n = 20 à 60 pages, montant pour 40 à 100 pages ; erreur de la case 2 « divisé par le prix en
    centimes » au lieu de « quotient renversé ».
  - Publiés : `81dda1bd` v0, v1, v3 à deux erreurs (la phase 0 en nommait deux) ; `24f7a007` « a − b » (sens de la
    diminution) ; `570a6e6b` « quotient de la colonne voisine » remplacé par « produit » (il vaut la réponse dès que
    le tableau est proportionnel) ; `d727be44` v1 « a − b » (baisse) ; `ef08a256` : à 50 %, « prix payé » et
    « réduction recopiée » retirés (égaux à la réponse).
- PR #4065 (lot), sans revue de code (données), mergée.
- **Commandes pour David** (chemins absolus du worktree de rangement, ids écrits sur sa branche) :
  `pnpm tsx /Users/david/Coding/js/ubumaths-wt-series-3e-fonctions-lineaires-rangement/scripts/create-questions.ts --dir /Users/david/Coding/js/ubumaths-wt-series-3e-fonctions-lineaires-rangement/scripts/questions/3-series-fonctions-lineaires --publier`
  puis, depuis le dépôt principal à jour : `pnpm tsx scripts/update-published-questions.ts --lot fonctions-lineaires-erreurs-3 --publier`.

## Journal

- 2026-12-14 : chapitre retrouvé, 10 points relevés, 17 modèles publiés retenus exportés et lus ; erreurs prévues
  manquantes relevées ; page unique publiée.
- 2026-12-14 : découpage et composition validés (« oui », quatre recommandations) ; phase 0 du lot proposée.
- 2026-12-14 : phase 0 du lot validée (« oui »). Lot écrit (14 neufs ; 15 publiés complétés par deux agents), essai
  local, PR #4065 ouverte.
- 2026-12-14 : #4065 mergée. Worktree de rangement ouvert sur `origin/main`. Création des brouillons et mise à jour
  des publiés demandées à David.
- 2026-12-14 : 15 publiés mis à jour par David (`fonctions-lineaires-erreurs-3`, 15/15 relus conformes) ; 14 brouillons
  créés en prod (A1 `10d707b8`, C1 `43430df7`, C2 `e80c3182`, C3 `3e820908`, C4 `e15a2da1`, C5 `2338ae38`, F1
  `cd5c813a`, M1 `65774413`, M2 `f1d532d5`, M3 `98c4172a`, M4 `f63c8200`, M5 `ea1ada2e`, P1 `5f535e68`, T1
  `aa186981`). Migration de rangement générée (`20261214121203_questions_3_series_fonctions_lineaires_rangement_tags.sql`) ;
  `migrations-rangement-tags.test.ts` vert avec (673 passés), rouge sans (5 échecs). `security-auditor` en cours.
- 2026-12-14 : `security-auditor` sans finding ; #4070 (migration de rangement) mergée ; `db:migrate` lancé par David.
  Vérifié en prod : les 14 brouillons ont leur nœud et leur tag (3-041, 3-042, 3-043, 3-036, 3-063). Relecture
  demandée.
- 2026-12-14 : relecture validée (« je valide ») ; `publier-lot` : simulation propre (14 passent le contrôle, aucune
  alerte de niveau de tag) ; publication demandée à David.
- 2026-12-14 : 14 modèles publiés par David (14/14 relus). Fichier des séries généré
  (`questions/series-3e-fonctions-lineaires-fichier.py`) : 18 séries, 99 questions (89 du bloc + 2 cartes + 8 de
  Préparation). Simulation en prod : 18 prêtes. Essai local (vrai modèle de chapitre présent en local, chapitre
  « Fonctions linéaires (essai) » de la classe JADE, 14 brouillons locaux publiés) : 18 enregistrées, rattachées,
  publiées ; relance = 0 écriture ; page côté prof vue (`--ordi`), 0 erreur de console. Écrit en prod par David :
  18 enregistrées, 18 rattachées ; vérifié en prod. #4072 mergée (un job navigateur annulé par le lanceur, relancé).
- 2026-12-14 : Préparations complétées, validé par David (« oui ») : 2de « Pourcentages et coefficient multiplicateur
  (4e, 3e) » ouverte par C4 et C5 ; 3e « Reconnaître et utiliser la proportionnalité » ouverte par 2 cartes de 6e
  (`73f8782c`, `5465dec6`), `niveauxPreparation` + « 6 ». Écrit en prod par David (1 série complétée par fichier),
  vérifié ; #4075. Composition et générateur mis à jour : le générateur redonne le fichier du dépôt (aux ids près), 101 questions.
- 2026-12-14 : chantier clos, journal archivé.
