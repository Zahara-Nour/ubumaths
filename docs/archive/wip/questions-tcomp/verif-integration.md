# T_COMP — Primitives et équations différentielles, Intégration : l'existant et le classement

Lecture seule, prod, 2026-12-11. Périmètre : TCOMP-245 à 258, 266 à 284, 350, 351, 354, 355, 356 (36 points).
Variations lues en SQL, une à une (énoncé, plages, conditions, cases, corrigé pour les modèles déjà au niveau T_COMP ;
énoncé et plages pour les candidats). `pnpm question:specs --apercu` n'a pas été lancé.
Bornes : `tcomp.json` (clé T_COMP) et `tcomp.md` (ltc-1 à ltc-10).

## 1. Modèles publiés déjà au niveau T_COMP

26 modèles tagués d'un point du périmètre, plus dd0ee69a (T_COMP dans `grades`, sans tag TCOMP).

### 1.1 OK (24)

| Point | Modèle(s)                  | Remarque                                                                                 |
| ----- | -------------------------- | ---------------------------------------------------------------------------------------- |
| 247   | 3dbc5a7b (4 var.)          | var. 4 : primitive de c/(x+a)² = f(ax+b) avec f = 1/x², dans la liste                    |
| 249   | 624bf511 (2)               | a = ±1 ou 1..3 ; asymptote, sens de variation                                            |
| 250   | efb12f4b (3)               | y' = ay, y' = ay + b, y' = polynôme ; premier ordre (ltc-6)                              |
| 251   | d0930e8c (8), fe25be0a (7) | 1/x sur ]0 ; +∞[, eˣ, 1/x², 1/√x, polynômes                                              |
| 252   | 0cbbbe91 (2), 5439aae4 (1) | 2uu' seulement, u = x² + m                                                               |
| 253   | 968f4295 (6)               | y' = ay, ay' sous les formes y' + ay = 0 et p·y' = q·y                                   |
| 254   | 32bb4b83 (3)               | a ≠ 0 toujours (1..6 ;±)                                                                 |
| 255   | 2a1413ff (5)               | a ≠ 0 ; solution générale avec C (`solution-ed`)                                         |
| 266   | 6ed907d7 (4)               | fonctions positives, aire de figures simples                                             |
| 269   | 7a0b795c (1)               | f croissante, f(a) peut être négatif : la propriété vaut pour toute f continue (voir Q3) |
| 270   | 822d0318 (3)               | x², 1/x, affine ; n ⩽ 5                                                                  |
| 271   | a32e6d38 (3)               | présentation : aire comptée négativement, aire ≠ intégrale                               |
| 272   | 95ee8348 (2), 5e702745 (2) | e^{−t²} (e^u admis), 1/(t² + c), t² + c                                                  |
| 276   | b52c53d8 (7)               | affine, e^{ax}, a/x, 2x/(x²+m), 4x(x²+m), polynôme, c/(cx+d) > 0                         |
| 277   | 76843d15 (4)               | affine, kx², eˣ, 1/x sur [1 ; e]                                                         |
| 279   | 164edf6b (3)               | f ⩾ g annoncé dans l'énoncé                                                              |
| 280   | f26151ff (2)               | vitesse → distance, débit → volume                                                       |
| 281   | 298e2335 (1)               | vitesse moyenne                                                                          |
| 350   | 2d480f3d (4), f01270c2 (2) | e^{x²}·2hx, e^{ax}, e^{ax+b}                                                             |
| 351   | 194a7c10 (2), 11eac96b (1) | u = ax + b > 0 sur ]−b/a ; +∞[ ou u = x² + m : jamais ln\|u\|                            |

Défaut d'écriture relevé (hors bornes) : **b52c53d8 var. 3**, corrigé étape 1 : `F(x)={{a}}ln(x)` sans
antislash — « ln » s'affiche en italique (lettres l·n). À corriger dans la même retouche qu'un tag.

### 1.2 Avec réserve (1)

- **3b396d9c** (267, Chasles, 3 var.) : p, q, r tirés dans ±1..9, donc des intégrales négatives, et var. 3 inverse
  les bornes (∫_b^a = −∫_a^b). Le BO T_COMP ne présente le signe quelconque qu'en « présentation » (TCOMP-271) et ne
  dit rien de l'orientation. Admissible si l'on lit Chasles comme le BO l'écrit, sans restriction ; à défaut, tirer
  p, q > 0 et garder var. 3 pour la Tle spé seule — impossible sans retirer T_COMP au modèle entier (Q4).

### 1.3 À trancher (1)

- **dd0ee69a** « Encadrer une intégrale » (2 var.) : contenu dans la borne de TCOMP-354 (var. 1 intègre
  m ⩽ f ⩽ M, m tiré dans −3..3 ; var. 2 lecture sur une courbe décroissante positive). **Mais la règle du nœud
  bloque** : le modèle est sur « positivité et inégalités » (notion « Calcul d'intégrales ») ; TCOMP-354 est sur
  « aire algébrique » (notion « Intégrale et aire »). Aucun point T_COMP n'est sur son nœud ni sur sa notion. Il porte
  donc T_COMP sans pouvoir porter de point (Q1).

## 2. Points sans modèle T_COMP publié : candidats

17 points sans modèle : 245, 246, 248, 256, 257, 258, 268, 273, 274, 275, 278, 282, 283, 284, 354, 355, 356.
Recherche : tous les modèles publiés sans T_COMP sur les nœuds des points, leurs notions et sous-notions (42), puis
par titres (aire, intégrale, primitive, différentielle, Euler, Monte-Carlo, valeur moyenne, rectangles, trapèzes)
dans tous les niveaux. Tous les candidats sont de Tle spé, sauf 4 de 1re spé.

### 2.1 Taguables tels quels (règle du nœud respectée)

| Point | Modèle                                                                                   | Pourquoi                                                                      |
| ----- | ---------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------- |
| 246   | 4329e837 « F est-elle une primitive de f ? » (3)                                         | (ax+b)eˣ, x ln x − x, ln(x²+c) : dérivées du programme                        |
| 248   | c79a1c43 « Solutions de y′ = ay + b » (3)                                                | QCM de cours, a ≠ 0 écrit                                                     |
| 256   | eaf0f7f5 « Démontrer que deux primitives… » (4)                                          | H = F − G, dérivée nulle ; `ranger` des étapes                                |
| 257   | 3885e298 « Démontrer la résolution de y′ = ay » (4)                                      | z = y e^{−ax} ; `ranger`                                                      |
| 258   | 5dfda1d8 « Programmer la méthode d'Euler » (3)                                           | `python-a-ecrire`, boucle `for`, liste : rien de neuf (borne d'algorithmique) |
| 258   | 848e62ff « Méthode d'Euler en Python » (3)                                               | lire un programme ; y' = ay + b, y' = f                                       |
| 274   | affbbde3 « Estimer graphiquement une intégrale » (2)                                     | f positive sur [0 ; 4], QCM                                                   |
| 275   | b9d542d5 « Estimer graphiquement une valeur moyenne » (1)                                | même format                                                                   |
| 282   | 0b85dc50 « Démontrer que la fonction intégrale d'une fonction positive croissante… » (4) | exactement le cas du BO (positive croissante)                                 |
| 283   | 894e6a02 « Programmer la méthode des rectangles » (3)                                    | x² + c, 1/x, eˣ                                                               |
| 284   | 4cf87b77 « Monte-Carlo pour une intégrale en Python » (3)                                | x³ sur [0 ; 2]                                                                |
| 356   | 4625cdec « Méthode des trapèzes en Python » (3)                                          | var. 3 invoque la convexité : au programme (TCOMP-260, 262)                   |
| 356   | 6d82f15f « Programmer la méthode des trapèzes » (3)                                      | x³ − cx, e^{−x²}, 1/x                                                         |

Bonus (points déjà couverts, modèle de plus) : 16974687 « Allure des solutions de y′ = ay » → 249 ;
9f47bf89 (xⁿ), 10c6d48e (1/√x), b46ed512 (eˣ) → 251. Tous dans la borne.

### 2.2 Avec réserve

- **dc5ae580** « Programmer Monte-Carlo » (284) : var. 3, quart de disque, écrit
  ∫_0^1 √(1 − x²) dx = π/4. √u avec u non affine est exclu des compositions (borne générale « Compositions ») ;
  ici le résultat est donné et l'élève n'écrit que `x**2 + y**2 <= 1`. Admissible comme habillage (esprit ltc-7).

### 2.3 Partiels

- **90ddb100** « Autres équations différentielles, équation logistique » → 245 : var. 1 (y' = y², vérifier une
  solution) et var. 4 (logistique, f(0) et limite, solution donnée) dans la borne. **Var. 2 hors borne** :
  f'' + ω²f = 0 avec cos et sin (ordre 2 exclu par ltc-6, pas de trigonométrie). **Var. 3 réserve** : changement
  g = 1/f pour la logistique — le BO dit « aucune connaissance exigible » sur la logistique.
- **b822359e** « Résoudre l'équation y′ = f » → 246 : var. 1 (polynôme) OK ; **var. 2 hors borne** pour k = 1, 2
  (cos x, sin x).
- **31defbfe** « Existence de primitives d'une fonction continue » : var. 1 tire √(x³ + 1) (k = 1), composition
  exclue ; var. 2 OK. Et l'existence des primitives n'est pas un libellé T_COMP (elle découle de TCOMP-272, sur un
  autre nœud) : **ne correspond à aucun point de son nœud**, à laisser.

### 2.4 Hors borne ou règle du nœud violée

- **fafe2d94** « Majorer une intégrale par une autre fonction », **74da1cd6** « Positivité et intégration des
  inégalités » : contenu proche de 354, mais sur « positivité et inégalités », comme dd0ee69a → règle du nœud (Q1).
- **a4fab858** « Encadrer Hₙ par des intégrales » : Σ employé comme outil de calcul (borne générale « le symbole Σ…
  son emploi comme outil de calcul n'est pas un objectif ») ; même nœud bloqué.
- **22f0fe4b** « Approcher une aire par deux suites adjacentes » : suites adjacentes et somme Σk², pas un
  libellé T_COMP → pas de point.
- **e332140f** « Coefficient d'une primitive (v′∘u)×u′ » : var. 1-2 uⁿu' (n ⩾ 2, exclu par TCOMP-252), var. 3
  cos(x²) ; seule var. 4 (1/(ax+b)²) tiendrait, et elle relève de 251, qui n'est pas sur son nœud.
- **1093da29**, **23402520**, **e002fdd3**, **31789847**, **264b9c11** : cos et sin (borne générale).
- **e05ecec7**, **a58eb1f2** (Monte-Carlo, 1re spé) et **a6d5ec1e**, **3907ac69** (Euler pour l'exponentielle, 1re
  spé) : contenu dans la borne de 284 / 258, mais nœuds « simulation », « dérivée », « Fonction exponentielle » →
  règle du nœud violée. Inutiles : 284 et 258 ont déjà des candidats sur le bon nœud.

### 2.5 Bilan après la recherche

Une migration de tags couvrirait **11 points de plus** : 246, 248, 256, 257, 258, 274, 275, 282, 283, 284, 356
(17 tags proposés en comptant les doublons de 258, 284, 356 et les 4 bonus). 245 suit si Q2 accepte un partiel… mais
un partiel ne peut pas recevoir T_COMP (toutes les variations doivent tenir) : 90ddb100 n'est taguable qu'après retrait
ou retouche des var. 2 et 3.

**Restent sans modèle : 6 points** — 245, 268, 273, 278, 354, 355.

## 3. Points restants : classement

Outils vérifiés : catalogue (`catalogue-outils.md`, vérifié le 2026-12-08) et `docs/wip/outils-manquants.md` :
` ```courbe ` avec `aire:` (domaine colorié), case choix, `ranger`, `python-a-ecrire`, `answerKind` primitive /
`solution-ed` / intervalles existent. Aucun outil neuf n'est nécessaire dans ce périmètre.

| Point                                                            | Classe                 | Ce qu'il faudrait                                                                                                                                                                      |
| ---------------------------------------------------------------- | ---------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 245 Notion de solution, sur des exemples                         | A                      | « combien de solutions de y' = 2y vérifient f(0) = 3 ? » (existence, unicité vues sur l'exemple), « f(x) = Ce^{2x} : quelle valeur de C donne f(0) = 3 ? » ; ou 90ddb100 retouché (Q2) |
| 268 Valeur moyenne : définition, approche graphique et numérique | A / B                  | définition μ = (1/(b − a))∫ en QCM ; « rectangle de même aire » sur ` ```courbe ` `aire:` (B)                                                                                          |
| 273 Théorème ∫ = F(b) − F(a)                                     | A                      | primitive **donnée** hors des formes du programme (x e^{−x}, x ln x − x), calculer ∫ par F(b) − F(a) ; distinct de 276 où l'élève trouve F                                             |
| 278 Calculer l'aire sous une courbe                              | A (+ B pour la figure) | f positive, primitive du programme, réponse en u.a. ; variante en cm² avec unités du repère données ; ` ```courbe ` `aire:` pour l'énoncé                                              |
| 354 Encadrer une intégrale                                       | —                      | dd0ee69a existe : question de nœud (Q1), pas de modèle à écrire                                                                                                                        |
| 355 Encadrer une valeur moyenne                                  | A                      | 7a0b795c fait déjà exactement cela, tagué 269 (Q3) ; sinon modèle neuf « m ⩽ f ⩽ M ⇒ m ⩽ μ ⩽ M » à partir d'une courbe                                                                 |

Aucun point en C ni en D.

**Démonstrations et algorithmes.** La Tle spé couvre ses démonstrations par des modèles « Démontrer… » à 4
variations : une case à compléter (H'(x) = ?), deux QCM « pourquoi cette étape ? » et un ` ```ranger ` des étapes
(eaf0f7f5, 3885e298, 0b85dc50), et ses algorithmes par une paire « lire le programme » (QCM, valeur renvoyée) /
« Programmer… » (`python-a-ecrire`, boucle exigée, tolérance 1e-9). Le même format convient en T_COMP : le BO dit
« démonstration possible » pour 256, 257, 282, et les algorithmes y sont en langage naturel ou Python sans notion
nouvelle — ce que ces modèles respectent (boucle `for`, liste, fonction). Les trois démonstrations et les quatre
algorithmes (258, 283, 284, 356) sont couverts par les tags du § 2.1, sans modèle neuf.

## 4. Questions à David

- **Q1 — « Encadrer une intégrale » est rangé à deux endroits.** Le point TCOMP-354 est classé sous « Intégrale et
  aire > aire algébrique », mais nos modèles qui encadrent une intégrale (dd0ee69a, et en Tle spé fafe2d94, 74da1cd6)
  sont sous « Calcul d'intégrales > positivité et inégalités ». Exemple : dd0ee69a demande « si −1 ⩽ f ⩽ 4 sur
  [0 ; 3], encadre ∫f » ; il est déjà ouvert aux élèves de T_COMP mais ne peut pas compter pour 354. Trois choix :
  (a) déplacer le point 354 sous « positivité et inégalités » (dd0ee69a se tague, et fafe2d94 / 74da1cd6 deviennent
  candidats) ; (b) déplacer dd0ee69a sous « aire algébrique » ; (c) retirer T_COMP de dd0ee69a et écrire un modèle
  neuf sous « aire algébrique ». Recommandation : (a), le nœud décrit le geste (intégrer une inégalité).
- **Q2 — Un modèle à moitié dans le programme.** 90ddb100 a 4 variations sur les équations différentielles « autres » ;
  une demande f'' + 4f = 0 avec cos(2x) (hors T_COMP), une autre fait poser g = 1/f dans la logistique. Pour le
  donner aux T_COMP (point 245), il faut le retoucher pour tous les niveaux (supprimer ou remplacer ces deux
  variations) ou écrire un petit modèle T_COMP neuf (« combien de solutions de y' = 2y vérifient f(0) = 3 ? »).
  Recommandation : modèle neuf, 90ddb100 reste à la Tle spé.
- **Q3 — 7a0b795c compte pour quel point ?** Il demande : « f croissante sur [−1 ; 4], f(−1) = −2, f(4) = 5 :
  encadre la valeur moyenne ». Il est tagué 269 (« la valeur moyenne est comprise entre les bornes de la fonction »)
  et porte mot pour mot le titre du point 355 (« Encadrer une valeur moyenne »). Un modèle ne porte qu'un point
  T_COMP. Le garder sur 269 et écrire un modèle pour 355, ou le passer sur 355 et écrire pour 269 un QCM de cours
  (« si 1 ⩽ f ⩽ 3, la valeur moyenne est… ») ? Recommandation : le passer sur 355 (c'est une capacité) et écrire le
  QCM de cours pour 269.
- **Q4 — Chasles avec des intégrales négatives.** 3b396d9c donne « ∫*{−2}^{1} f = −5 et ∫*{1}^{4} f = 3, calcule
  ∫_{−2}^{4} f », et inverse les bornes dans une variation (∫_4^{−2} f = ?). Le programme T_COMP ne fait que
  « présenter » les fonctions de signe quelconque. Le garder tel quel en T_COMP (recommandé : c'est Chasles comme le
  BO l'écrit) ou le réserver à la Tle spé ?
- **Q5 — Tags en une migration.** Taguer T_COMP les 13 modèles du § 2.1, les 4 bonus et dc5ae580 (réserve du § 2.2),
  soit 11 points de plus, en une seule migration, en même temps que la correction d'affichage de b52c53d8 ?
