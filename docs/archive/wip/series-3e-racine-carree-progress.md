# Chantier `series-3e-racine-carree` — séries « Je vérifie que j'ai compris », Racine carrée et fonction carré (3e)

## Reprendre ici

_Mis à jour le 2026-12-15 : chantier clos._

- **État** : fait. 13 modèles neufs publiés et rangés, 11 publiés complétés (erreurs prévues), 13 séries en prod
  (12 du bloc + 1 de Préparation), `scripts/series/chapitres/3-racine-carree.json` (#4161, #4168) · **Prochaine
  action** : aucune · **En attente de David** : rien · **Pièges en cours** : aucun · **Worktree / branche** : aucun.

---

## Chapitre (prod, lecture seule, 2026-12-15)

- Modèle de chapitre **« Résoudre x² = a : racine carrée et fonction carré »**, `4cdc72a5-0938-48ea-93f0-d570232dfb8b`,
  grades `3`, `draft`. Chapitres de classe liés : **0**. Aucune série.
- 5 points reliés :

| Point | Contenu                                           | Nœud                            | Notion (parent)                                |
| ----- | ------------------------------------------------- | ------------------------------- | ---------------------------------------------- |
| 3-008 | Résoudre analytiquement x² = a                    | x² = a `56e495a5`               | Équations : produit et quotient (Algèbre)      |
| 3-053 | Résoudre graphiquement x² = a                     | x² = k, x² < k `b43e40ab`       | Fonction carré `fef2a93e` (Fonctions)          |
| 3-009 | Résoudre des problèmes utilisant la racine carrée | techniques de calcul `3a66f13e` | Racines carrées : calculs (Nombres et calculs) |
| 3-046 | Représenter la fonction carré                     | définition et courbe `9f59bc2b` | Fonction carré                                 |
| 3-049 | Utiliser une boucle conditionnelle                | boucle non bornée `04da83a6`    | Boucles                                        |

- BO (3-nombres.md, « Racine carrée ») : automatisme « carrés des entiers de 0 à 12 » (sans point) ; prolongements :
  parabole et foyer, **algorithmes d'extraction de racines carrées** (→ série Algorithmes).
- « x² = a » (Algèbre) et « techniques de calcul » (Nombres et calculs) n'ont **aucun nœud commun** (deux racines).

## Inventaire (prod, publiés, 2026-12-15)

`question:specs` lancé sur chacun (tous verts ; avertissements d'erreurs prévues ci-dessous, variations depuis 0).

| Modèle     | Niv. | Var. | Point | Contenu                                    | Sans erreur prévue |
| ---------- | ---- | ---- | ----- | ------------------------------------------ | ------------------ |
| `3806ee3d` | 3    | 5    | 3-008 | Résoudre x² = a (`S = {…}`)                | v0 à v4            |
| `70449b92` | 3    | 4    | 3-009 | Côté d'un carré d'aire donnée              | v0 à v3            |
| `d9eb247d` | 3    | 3    | 3-009 | Agrandir une aire, rayon d'un disque       | v2                 |
| `b14419e7` | 3    | 3    | 3-009 | Échelle, écran (Pythagore)                 | v1, v2             |
| `9fa43ab4` | 3    | 3    | 3-009 | Droite et cercle (corde)                   | —                  |
| `7407f328` | 3    | 3    | 3-046 | Courbe, tableau, point sur la courbe       | v1                 |
| `8cb2cdfd` | 3    | 3    | 3-053 | x² = a graphiquement                       | v0 (2 cases), v1   |
| `4ce8eb3c` | 3    | 7    | 3-049 | Boucle « répéter jusqu'à » (faire tourner) | v0 à v3            |
| `ee87b7b1` | 3    | 3    | 3-049 | Boucle en blocs (écrire)                   | — (bloc `calcul`)  |
| `be35cd63` | 5    | 1    | 5-029 | Carrés de 0 à 12                           | v0                 |
| `99f5a54a` | 4    | 1    | 4-019 | √ d'un carré parfait                       | v0                 |
| `ce6c3465` | 4    | 2    | 4-019 | (√a)², √a × √a                             | v0, v1             |
| `ee4e4979` | 4    | 8    | 4-019 | Une racine existe-t-elle ? (choix)         | —                  |
| `207d451a` | 4    | 3    | 4-020 | Encadrer √n                                | v0, v1             |

Aucun Cours ni Méthode de 3e. Aucun modèle de ces notions rangé sous un autre chapitre. Écartés : `4df558f0`, `8919c37b`
(4e, doubles), `f702d75c`, `8def23f0` (chapitres 8 et 4), modèles de 2de (`ac9579d6`, `0d18da49`, `37f39db3`…).

## Découpage et composition (validations 1 et 2, proposées le 2026-12-15)

Données : [`questions/series-3e-racine-carree-composition.py`](../../wip/questions/series-3e-racine-carree-composition.py).
Page unique : https://claude.ai/artifact/28gpppuzN87xAcTkMVokwU

| Partie                | Groupe                      | Notion               | Types                           |
| --------------------- | --------------------------- | -------------------- | ------------------------------- |
| Équation x² = a       | Résoudre x² = a             | x² = a               | Cours · Méthodes · Applications |
| Équation x² = a       | Racine carrée en situation  | techniques de calcul | Méthodes · Problèmes            |
| Équation x² = a       | —                           | x² = a (question 2)  | Bilan                           |
| Fonction carré        | La fonction carré           | définition et courbe | Cours · Applications            |
| Fonction carré        | Résoudre graphiquement      | x² = k, x² < k       | Méthodes · Applications         |
| Fonction carré        | —                           | Fonction carré       | Bilan                           |
| Boucle conditionnelle | Approcher une racine carrée | boucle non bornée    | Algorithmes                     |

12 séries du bloc + 1 de Préparation (« Carrés et racines carrées », niveaux 4 et 5) : 62 questions et 2 cartes
(`--total` du script). **13 modèles à écrire** : C1–C5 (2 cartes), M1–M4, P1, A1, ALG1, ALG2. **11 publiés à
compléter** (erreurs prévues) : voir `COMPLETER` dans le script.

### Questions posées à David

1. Trois parties et leurs groupes, rangements ci-dessus, Algorithmes sans bilan ? Recommandation : oui.
2. Bilan de « Équation x² = a » sous « x² = a » (aucun nœud commun à ses deux groupes) ? Recommandation : oui.
3. `3806ee3d` répond `S = {…}` (forme du lycée) : le garder tel quel, erreurs prévues dans cette forme, et signaler
   la question au chantier `corrections-modeles` ? Recommandation : oui.
4. Préparation en une série (6 q.), `niveauxPreparation` `["4", "5"]`, erreurs prévues de ses modèles dans le lot ;
   `niveauxAcceptes` vide ? Recommandation : oui.
5. Pas de « Pour aller plus loin » ; le balayage de √a en Algorithmes ? Recommandation : oui.

### Réponse de David (2026-12-15)

« oui » à la page et aux cinq recommandations : trois parties, rangements du tableau, Algorithmes sans bilan ; bilan de
« Équation x² = a » sous « x² = a » ; `3806ee3d` gardé en `S = {…}`, erreurs prévues dans cette forme, question
signalée au chantier `corrections-modeles` ; Préparation en une série, `niveauxPreparation` `["4", "5"]`,
`niveauxAcceptes` vide ; pas de « Pour aller plus loin », balayage de √a en Algorithmes.

## Lot des modèles : phase 0 (validée le 2026-12-15)

13 modèles neufs, en brouillon, `grades: ['3']`, un point de 3e par modèle, rangés sur le nœud de leur point (les cinq
points sont sur leur nœud). Titres vérifiés absents de la prod. **Formes** : Cours = 2 cartes (`courseCard`, chacune un
modèle à part) et vrai/faux ou choix simple ; Méthodes = choix **simple** sans calcul, ou étapes à ranger ; Problèmes
et Algorithmes = cases. Chaque variation a un coup de pouce. **Énoncés** (enonces-redaction.md) : phrase à trou
(« L'équation $x^2 = 7$ a … »), consigne d'un problème dans l'énoncé, à l'impératif, avec un point ; aucune consigne
commune ne s'applique (pas de formule seule). **Erreurs prévues** : trois par case à écrire (P1, ALG1), vraies erreurs
d'élèves, avec leur message, vérifiées sur tous les tirages (aucune ne tombe sur la bonne réponse, deux erreurs d'une
case jamais égales) ; choix, vrai/faux et étapes n'en ont pas : le piège de chaque option va dans la correction.
**Question d'accès** : personne ne lit rien de neuf (brouillons, visibles des seuls admin et prof).

**A. Résoudre x² = a · Cours** (3-008, « x² = a »)

1. C1 « Carte : l'équation x² = a » : √a, nombre positif dont le carré vaut a ; a > 0 : deux solutions √a et −√a ;
   a = 0 : une, 0 ; a < 0 : aucune (un carré est positif ou nul) ; exemples x² = 49, x² = 5, x² = −4.
2. C2 « Cours : vrai ou faux sur l'équation x² = a » : 4 var. (x² = 9 a pour seule solution 3 : faux ; x² = −4 n'a
   pas de solution : vrai ; x² = 0 a deux solutions : faux ; les solutions de x² = 7 sont √7 et −√7 : vrai). ×2
3. C3 « Cours : combien de solutions pour x² = a ? » : choix simple (deux / une / aucune), 3 var. (a > 0 tiré ; a = 0 ;
   x² + c = 0, c > 0 tiré). ×2

**B. Résoudre x² = a · Méthodes** (3-008)

1. M1 « Méthode : par quoi commencer pour résoudre une équation avec x² ? » : choix simple, 3 var. (kx² = c → diviser
   par k ; x² − b = c → ajouter b ; x² + c = 0 → isoler x², aucune solution ; pièges : prendre la racine tout de
   suite, diviser par 2, soustraire k). ×2
2. M2 « Méthode : les étapes pour résoudre une équation avec x² » : kx² − c = 0, 4 étapes à ranger (kx² = c ; x² = a ;
   a > 0 donc deux solutions ; x = √a ou x = −√a, valeurs tirées entières). ×1

**C. Racine carrée en situation · Méthodes** (3-009, « techniques de calcul »)

1. M3 « Méthode : quel calcul donne la longueur ? » : choix simple, 3 var. (côté d'un carré d'aire A → √A ; rayon d'un
   disque d'aire A → √(A ÷ π) ; hauteur d'une échelle (Pythagore) → √(L² − d²) ; pièges du tableau de composition). ×2

**D. Racine carrée en situation · Problèmes** (3-009)

1. P1 « Problème : la chute d'un objet et le périmètre d'un carré » : une case avec unité, 2 var. — chute : d = 5t²,
   durée de chute depuis h m, arrondie au dixième (la solution négative écartée dans la correction) ; erreurs : h ÷ 5
   sans racine, √h ÷ 5, √h ; périmètre d'un carré d'aire A (carré parfait) : erreurs : √A sans × 4, A ÷ 4, 4A. ×2

**E. La fonction carré · Cours** (3-046, « définition et courbe »)

1. C4 « Carte : la fonction carré » : f(x) = x², tableau de −3 à 3, courbe (parabole, bloc `courbe`), symétrique par
   rapport à l'axe des ordonnées, sommet O ; deux opposés ont la même image ; image toujours positive ou nulle.
2. C5 « Cours : la fonction carré en 3e, vrai ou faux » : 4 var. (l'image de −3 est −9 : faux, valeur tirée ; la
   courbe passe par (2 ; 4) : vrai ; −2 et 2 ont la même image : vrai ; la courbe est une droite : faux). ×2

**F. Résoudre graphiquement · Méthodes** (3-053, « x² = k, x² < k »)

1. M4 « Méthode : résoudre x² = a avec la courbe » : choix simple, 2 var. (x² = a : tracer y = a et lire les
   abscisses des points d'intersection ; pièges : lire les ordonnées, tracer x = a, lire l'image de a ; y = −a ne
   coupe pas la courbe → aucune solution ; pièges : deux solutions a et −a, une solution 0, √a). ×2

**G. Résoudre graphiquement · Applications** (3-053)

1. A1 « Valeurs approchées des solutions de x² = a sur la courbe » : choix simple, courbe et droite y = a (a non carré,
   2 à 8, grille au pas 1, vérifiée sur petit téléphone), 2 var. (« environ » −√a et √a au dixième ; pièges : √a
   seul, −a et a, −a² et a²). ×1

**H. Approcher une racine carrée · Algorithmes** (3-049, « boucle non bornée »)

1. ALG1 « Approcher une racine carrée par balayage » : programme Scratch, une case, 2 var. — « x prend 0 ; répéter
   jusqu'à ce que x × x > a : ajouter 1 à x ; dire x − 1 » (la partie entière de √a ; erreurs : x sans le − 1,
   a ÷ 2, √a arrondi quand il diffère) ; compteur n au pas de 1 jusqu'à n × n > 100a, puis « dire n / 10 » (valeur
   par excès au dixième ; erreurs : un dixième de moins, n sans la division, a ÷ 2). ×2
2. ALG2 « Balayage : la condition d'arrêt de la boucle » : choix simple (x × x > a ; pièges : x > a, x × x = a qui ne
   s'arrête pas si a n'est pas un carré, x > √a qui suppose √a connu). ×1

**I. Modèles publiés à compléter** (`export-question-templates.ts`, puis `update-published-questions.ts` lancé par David)

Trois erreurs par case quand trois vraies erreurs existent, vérifiées sur tous les tirages :

1. `3806ee3d` v0 à v4 (forme `S = {…}` gardée) : solution négative oubliée ; a ÷ 2 (ou ±a ÷ 2) ; ±√a pour a < 0
   (v2) ; v3 : ±p²/q ou ±p/q² ; v4 : ±√c sans diviser par k.
2. `70449b92` v0 à v3 : A ÷ 4 ; A ÷ 2 ; v1 : valeur arrondie au lieu de la valeur exacte ; v3 : (L + l) ÷ 2.
3. `d9eb247d` v2 : √A sans ÷ π ; A ÷ π sans racine ; √(A ÷ 2π).
4. `b14419e7` v1, v2 : somme des carrés au lieu de la différence ; racine oubliée ; différence des longueurs.
5. `7407f328` v1 : −n² pour n négatif ; 2n ; n.
6. `8cb2cdfd` v0 (deux cases) : −a et a ; −a² et a² ; v1 (x² = 0, case x = 0) : aucune erreur d'élève à prévoir dans
   une case numérique, avertissement gardé, raison au journal.
7. `4ce8eb3c` v1 à v3 : un tour de trop ou de moins ; dernier ajout oublié ; seuil donné tel quel.
8. Préparation : `be35cd63` (2a ; a + 2 ; 10a, gardés hors des tirages où ils coïncident) ; `99f5a54a` (a² ; a²÷2 ;
   2a… sur le radicande) ; `ce6c3465` (√a ; 2a ; a²) ; `207d451a` v0 (deux cases : m − 1 et m ; n ÷ 2 ; entiers
   encadrant n au lieu de √n).

Bilans (composition validée) : C2, C3, M1, M3, P1 (partie 1) ; C5, M4, A1 (partie 2), un exemplaire chacun.

## Journal

- 2026-12-15 : chapitre retrouvé (5 points), 14 modèles exportés et lus variation par variation, `question:specs` sur
  chacun ; découpage et composition publiés sur une seule page.
- 2026-12-15 : découpage, composition et les 5 recommandations validés (« oui ») ; phase 0 du lot proposée.
- 2026-12-15 : phase 0 validée (« oui ») ; worktree ouvert.
- 2026-12-15 : lot écrit (`questions/series-3e-racine-carree.py`, `questions/series-3e-racine-carree-publies.py`,
  `questions/series-3e-racine-carree-fichier.py`) ; `question:specs` vert sur les 24 fichiers ; erreurs prévues de P1,
  ALG1 et des 11 publiés vérifiées sur tous les tirages ; simulation `create-questions` (13 à créer, 0 refus) et du lot
  `racine-carree-erreurs-3` (11 à modifier, specs neuves rouges sur le contenu actuel) ; rendu vu (aperçu admin :
  courbes, Scratch, carte) ; fichier des séries essayé en local (chapitre « Racine carrée et fonction carré (essai) »
  de la classe JADE, lié au vrai modèle) : 13 enregistrées, rattachées, publiées, relance vide, page du prof vue,
  0 erreur de console.
- Écarts à la phase 0 (erreurs prévues des publiés) : `3806ee3d` v2 une seule erreur (x² = 0 n'admet que ∅ comme
  vraie erreur), v4 deux ; `8cb2cdfd` v0 deux par case (r et −r au lieu de ±a², qui coïncide avec −1 pour r = 1) ;
  `d9eb247d` v2 √(A ÷ 2π) au lieu de A ÷ 2π (coïncide avec √A arrondi pour A = 39, 40) ; quelques valeurs de
  remplacement gardées par `{{if}}` là où une erreur tomberait sur la bonne réponse (ex. `be35cd63` a = 0).
  `8cb2cdfd` v1 (x² = 0) sans erreur prévue : aucune vraie erreur dans une case numérique.
- Pièges : `$i$` dans un message est lu comme le nombre imaginaire (« la variable i » hors formule) ; `\sqrt{ 20 }`
  est réécrit `\sqrt{20}` dans les messages.
- 2026-12-15 : 13 brouillons créés en prod par David (ids dans les fichiers) ; migration de rangement générée (13
  rangés : 3-008 ×5, 3-009 ×2, 3-046 ×2, 3-049 ×2, 3-053 ×2) ; `migrations-rangement-tags.test.ts` vert avec (793
  passés), rouge sans (5 échecs) ; `security-auditor` : aucun finding bloquant, personne ne gagne ni ne perd d'accès ;
  un finding faible antérieur (policy `question_template_points_read_authenticated` en `using (true)`) inscrit au
  registre (L205). `check:incremental` : 0 erreur.
- 2026-12-15 : PR #4161 mergée (CI verte) ; `db push --dry-run` : seule `20261215180804_…racine_carree…` en attente.
- 2026-12-15 : migration appliquée en prod par le `db:migrate` de la session « sixieme » ; vérifié (MCP) : 13
  brouillons, chacun sur son nœud avec un seul point (3-008 ×5, 3-009 ×2, 3-046 ×2, 3-049 ×2, 3-053 ×2).
- 2026-12-15 : 13 modèles publiés par David (`publier-lot`), 11 publiés complétés (`update-published-questions`, 11/11
  relus conformes) ; 13 séries créées en prod par David (13 rattachées, 0 chapitre lié), vérifiées (MCP) ; #4168
  mergée. `3806ee3d` (forme `S = {…}`) inscrit au registre (D55) pour le lot de reprise des énoncés. Préparation de
  2de « Carrés, racines carrées et inverses » ouverte par C4 et C5 (PR #4170). Chantier clos, journal archivé.
