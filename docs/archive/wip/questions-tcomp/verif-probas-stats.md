# T_COMP — Probabilités et statistique, Répartition des richesses : existant et classement

Vérifié le 2026-12-11, lecture seule (prod, `execute_sql` SELECT ; `pnpm question:specs --apercu` sur
chaque modèle cité, base PRODUCTION en lecture seule). Bornes : `tcomp.json` / `tcomp.md` (ltc-2 petit_n,
ltc-3 limite, ltc-4 lecture, ltc-5 comme_quartiles, ltc-7 habillage, ltc-9 notion).

Périmètre : 67 points actifs (TCOMP-285 à 329, 357 à 376, et TCOMP-202, 331 pour « Répartition des
richesses » ; aucun autre point T_COMP sous cette rubrique). **30 points ont au moins un modèle publié
au niveau T_COMP, 37 n'en ont pas** (dont 302, tagué seulement par des modèles de 2de).

Règle du nœud vérifiée pour les 36 modèles T_COMP : toutes conformes (30b597c3 et 4ff9d049, sur
« expression de la loi » et « schéma de Bernoulli », portent TCOMP-367 dont le nœud est leur notion
« Loi binomiale »).

## 1. Modèles publiés au niveau T_COMP (36)

Aucun corrigé ne passe par une factorielle (recherche `factor`, `n!` dans les variations : 0) ; aucune
loi normale ; specs toutes vertes, tirages tous réussis (5 par variation). Le seul « NON importable » du
script vient des clés `created_at/updated_at/created_by` de la ligne en base, pas du modèle.

**OK (33)** :

- Lois discrètes : 3cb90b97 (285), 4dcbae71, 07ebdcbe (288 ; chemins de l'arbre, cas n = 0, 1, n),
  ef3c495c (361, relation de Pascal sur une ligne donnée), 970dab52 (362), a95a9c0d (290 ; n ⩽ 5,
  p = 1/q ou décimal, coefficient lu, conforme à ltc-2 petit_n), dbee4649 (291), 38001c3f (363 ;
  variance np(1 − p) puis σ, admis), 77498f1b (295), 4943ca05, f0c8c1fc, 7a58b19e (297 ; table de
  P(X ⩽ k) fournie, n = 20 à 40), 6c80b4ec (299 ; seuil et intervalle bilatéral à la table),
  13e2d419 (298 ; P(X = k), P(X ⩽ k) = 1 − (1 − p)^k, P(X > k)), 7d3632bb (301), 76b4061b (365),
  30b597c3, 4ff9d049 (367), ea8d7ae6 (368).
- Lois à densité : 88202a40 (313), 3cfcc718 (314 ; densités constante et kx sur un segment),
  c6b5894c (315 ; exponentielle par F(x) = 1 − e^{−λx}), 89e16891 (315 ; uniforme), df88eea9 (316 ;
  densités polynomiales sur un segment, primitives du programme), 6b26aba3 (370), d9ac0141 (372),
  441d7ed2 (373), 63ee5d66 (376 ; E = 1/λ de cours, aucune variance).
- Statistique à deux variables : 49fac266 (321), 860f59fc, a6cc7712 (322 ; r donné ou lu sur le nuage,
  jamais calculé : conforme à ltc-4), 17f35a67 (323 ; z = ln y, k = e^b), 1c65d58e (326), a573d517 (328).

**Avec réserve (3)** :

- **1043c29e** (359, « écart type ») : la seule variation demande la **variance** p(1 − p) ; le BO de
  T_COMP nomme l'écart type σ = √(p(1 − p)). Calcul juste et hérité de 1re spé, mais le point n'est pas
  celui demandé (Q1).
- **b71b4874** (357) : la variation « gain = double du numéro » passe par E(2X) = 2E(X) (linéarité,
  1re spé). Hors des contenus de T_COMP, mais héritage du tronc de 1re spé ; je l'admets.
- **6c80b4ec** (299) : intervalle [a ; b] à queues α/2 pour ℬ(40 ; 0,25), non centré en n/2. La borne
  dit que « les thèmes donnent » I centré pour ℬ(n ; 1/2) et I = [0 ; k] : exemples, pas une limite.
  Je l'admets.

Aucun modèle T_COMP hors borne.

## 2. Points sans modèle T_COMP : candidats d'autres niveaux

Requête : modèles publiés sans T_COMP dont le nœud est celui du point, ou dont la notion (parent d'une
sous-notion) l'est ; puis titres proches à tous les niveaux. 26 candidats lus avec `question:specs`.

**Taguables tels quels (ajouter T_COMP + le point)** :

| Point | Modèle                                                  | Niveaux actuels      | Remarque                                                       |
| ----- | ------------------------------------------------------- | -------------------- | -------------------------------------------------------------- |
| 286   | ef34cc66 « Cours : loi de Bernoulli »                   | 1_TECHNO             | 4 var. : valeurs 0/1, P(X = 1), paramètre                      |
| 358   | 4ccf75c2 « Espérance d'une loi de Bernoulli »           | 1_TECHNO             | E = p, contexte, tableau                                       |
| 289   | 9fa1b0e9 « B(n ; p) : ce que compte X »                 | T_TECHNO             | événements {X = 0}, valeurs 0..n                               |
| 292   | bacd052e « Diagramme en bâtons d'une loi binomiale »    | T_TECHNO             | lire p ; Python avec la ligne du triangle (pas de factorielle) |
| 303   | f2ed0ea0, d8c9cb60, 42bb2d66                            | 1_SPE/1_GEN/1_TECHNO | répétitions indépendantes, n ⩽ 4                               |
| 303   | 7e357962 « Probabilité d'une issue »                    | T_SPE                | n jusqu'à 7, épreuves indépendantes                            |
| 317   | 2bf630e5 « Simuler un échantillon de Bernoulli »        | 1_TECHNO, 1_SPE      | `random() < p` = uniforme sur [0 ; 1[                          |
| 318   | b107cbf1, c1e35c06 « Simuler un échantillon en Python » | T_SPE                | somme / moyenne de n tirages                                   |
| 319   | 7461bb44 « Lire un nuage de points »                    | 1_GEN, 1_TECHNO      |                                                                |
| 325   | f3cb0c7a « Représenter … par un nuage de points »       | 1_GEN, 1_TECHNO      | geste `placer:`                                                |
| 320   | 4f328c8c « Le point moyen d'un nuage »                  | 1_GEN, 1_TECHNO      |                                                                |
| 324   | ef8ade24 « Interpolation ou extrapolation ? »           | 1_GEN                | var. 4 = regard critique                                       |

Un modèle ne porte qu'un point T_COMP : pour 303, n'en taguer qu'un ou deux suffit (d8c9cb60 et
7e357962 couvrent « au moins une fois » et n quelconque).

**Avec réserve** :

- **04e65a91** « Coefficients binomiaux au triangle de Pascal (n ⩽ 10) » (T_TECHNO) → **296**. Var. 1
  et 2 : construire le triangle ; var. 3 : symétrie et cas particuliers (contenu de 362, mais dans les
  bornes, aucune factorielle). Taguable 296.
- **303aeac2** « Modéliser par des épreuves indépendantes » (T_SPE) → 303 : écrit l'univers
  {S ; S̄}³ (produit cartésien, « notion » par ltc-9) ; admissible.

**Partiels (ne se taguent pas tant qu'une variation sort)** :

- **3fec6b41** « Déterminer un ajustement affine » (1_GEN, 1_TECHNO) → 327 : seule la var. « a et b
  donnés par la calculatrice, à arrondir » tient ; les var. **Mayer** (deux sous-nuages) et **au
  jugé** ne sont pas la droite des moindres carrés du BO de T_COMP. Une variation à réserver à un
  niveau est interdite : à reprendre en modèle neuf pour 327.
- **eb12ac14** « Arbre d'une succession » (T_SPE) → 303 : var. 2 (indépendance lue sur l'arbre)
  conforme ; var. 1 dénombre les issues (2 × 3 × 4), hors ltc-9 « notion ».

**Hors borne** :

- **040b57c3** « Démontrer l'espérance de la loi binomiale » (T_SPE) → 306 : démonstration par
  X = X₁ + … + Xₙ et linéarité de l'espérance d'une **somme de variables** (contenu de T_SPE, absent de
  T_COMP), n jusqu'à 10 ; la borne de 306 est n ⩽ 3 (calcul direct de la loi).
- **883c9922** « Compléter l'arbre de trois épreuves » (T_SPE) → 303 : épreuves **dépendantes**, alors
  que la borne de 303 est « répétition d'expériences indépendantes » (relève plutôt de 302).
- **7d9d9b81** « Formule des coefficients binomiaux » (T_SPE) : factorielle (borne de 288/296).
- **92efdd46** « Programmer en Python une expérience aléatoire » (2de) → 317 : dé simulé par
  `randint`, pas à partir d'une uniforme sur [0 ; 1] ; ne correspond pas au point.

**Violent la règle du nœud** :

- **42bb2d66** pour **360** (arbre d'un schéma de Bernoulli) : le modèle est sur « épreuves
  indépendantes successives », le point sur « schéma de Bernoulli » (frères sous des notions
  différentes). Taguable 303 seulement (ci-dessus).
- f2ed0ea0, d8c9cb60 pour **287** (schéma de Bernoulli) : même raison ; 9fa1b0e9 (nœud notion « Loi
  binomiale ») ne peut pas porter 287 (point sur une sous-notion).

**Ne correspondent pas** : les 20 modèles de 1re spé sur le nœud « espérance » (TCOMP-300) traitent
une loi donnée par un tableau, pas « l'espérance des lois du programme dans un problème ».
de8fa591, aced2e6c (Sₙ, Mₙ, variance d'un échantillon : contenus de T_SPE) pour 318.

**TCOMP-302** (signalé, pas compté comme manque de tag) : tagué par 5 modèles de 2de, aucun au niveau
T_COMP ; l'ajout propre à T_COMP est **Bayes**. 69a05f98 « Probabilité « inverse » à partir d'un
arbre » (1_SPE, T_TECHNO ; nœud « probabilités totales », sous la notion du point) est taguable 302
tel quel (4 var., P_B(A) = P(A ∩ B)/P(B)) — voir Q5. Non lus : a9c71276 « Test de dépistage »,
ecf4d46b « Probabilités totales » (T_SPE).

Candidats en plus pour des points déjà couverts (non nécessaires, non tous lus) : e56be9b5 (290, lu,
conforme), 98ce1795 et 96be181c (361), 43f1fd84 et f88cc70d (321, somme des carrés en Python, lus,
conformes), 80850db7 / 007822c5 / 50bf587d (323, T_TECHNO, non lus : vérifier qu'ils n'emploient pas
le log décimal, absent de T_COMP).

## 3. Points restant sans modèle (après les tags du § 2) : classement

Restent **24 points** si tous les tags du § 2 sont posés (37 − 302 − 12 points couverts : 286, 289,
292, 296, 303, 317, 318, 319, 320, 324, 325, 358 ; 327 reste, 3fec6b41 n'étant que partiel).

Aucun n'exige d'outil neuf (catalogue vérifié le 2026-12-08, `outils-manquants.md` § 1 ne contient que le
n° 120, hors sujet). **Aucun C, aucun D.**

| Point | Contenu                             | Classe | Comment                                                                                                                              |
| ----- | ----------------------------------- | ------ | ------------------------------------------------------------------------------------------------------------------------------------ |
| 202   | Déciles                             | A + B  | série en tableau, D1/D9 par la convention des quartiles (ltc-5) ; lecture sur ` ```frequences-cumulees ` pour des données en classes |
| 331   | Rapport interdécile D9/D1           | A      | D1, D9 donnés ou lus, quotient ; distracteur D9 − D1                                                                                 |
| 287   | Schéma de Bernoulli                 | A      | n, succès, indépendance (QCM), n quelconque                                                                                          |
| 360   | Arbre d'un schéma de Bernoulli      | B      | ` ```probtree ` (compléter / lire), modèle neuf sur le nœud « schéma de Bernoulli »                                                  |
| 293   | Loi géométrique : définition        | A      | X = rang du premier succès, valeurs k ⩾ 1 (QCM ; distracteur k ⩾ 0)                                                                  |
| 364   | Loi géométrique : expression        | A      | écrire P(X = k) = (1 − p)^{k−1} p (forme, pas valeur)                                                                                |
| 366   | Loi géométrique : représentation    | B      | ` ```loi ` / barres, comme bacd052e (bâtons décroissants, premier bâton = p)                                                         |
| 294   | Propriété caractéristique (contenu) | A      | QCM sur l'énoncé P_{X>m}(X > m + n) = P(X > n)                                                                                       |
| 300   | Espérance des lois dans un problème | A      | comparer deux stratégies (binomiale / géométrique / uniforme), jeu équitable                                                         |
| 304   | Démo E(Bernoulli)                   | A      | format « Démontrer » (étapes en QCM + ordre)                                                                                         |
| 369   | Démo σ(Bernoulli)                   | A      | idem, V = E(X²) − p² ou définition                                                                                                   |
| 305   | Démo E(uniforme discrète)           | A      | idem, avec 1 + … + n = n(n + 1)/2 (1re spé)                                                                                          |
| 306   | Démo E(binomiale), n ⩽ 3            | A      | calcul direct de la loi pour n = 2, 3 (pas la linéarité, cf. 040b57c3)                                                               |
| 307   | Démo absence de mémoire (géom.)     | A      | P(X > k) = (1 − p)^k puis quotient ; étapes                                                                                          |
| 308   | Notion de densité                   | B      | ` ```courbe ` + `aire:` (comme 6b26aba3) : aire totale 1, P = aire                                                                   |
| 309   | Fonction de répartition             | A + B  | F(x) = P(X ⩽ x) lue en aire ; F(b) − F(a)                                                                                            |
| 310   | Espérance : expression intégrale    | A      | choisir / écrire ∫ x f(x) dx (QCM de formes)                                                                                         |
| 371   | Variance : expression intégrale     | A      | idem ∫ (x − E)² f(x) dx, sans calcul lourd                                                                                           |
| 311   | Uniforme : densité                  | A + B  | 1/(b − a) ; courbe constante                                                                                                         |
| 374   | Uniforme : variance                 | A      | (b − a)²/12                                                                                                                          |
| 312   | Exponentielle : densité             | A      | λe^{−λx}, lire λ ; densité sur [0 ; +∞[ par limite (ltc-3)                                                                           |
| 375   | Exponentielle : répartition         | A      | F(x) = 1 − e^{−λx}, calcul de F(t)                                                                                                   |
| 327   | Droite de régression                | A      | a et b de la calculatrice à arrondir ; « par calcul » : Q3                                                                           |
| 329   | Démo moindres carrés                | A      | étapes : pour a fixé, Σ(yᵢ − axᵢ − b)² minimal en b = ȳ − a x̄ (second degré), donc G sur la droite                                   |

**Démonstrations et algorithmes** : la Tle spé les couvre par des modèles « Démontrer … » (040b57c3,
3ca56be0, 185496e9, a4b9281f : 4 variations = étapes à choisir en QCM, un calcul d'exemple, puis
« étapes dans l'ordre » à ranger) et « Programmer … en Python » (c1e35c06, 36248788 : bloc
` ```python-a-ecrire ` jugé sur des essais, `exiger: boucle`) doublés d'un « Simuler … » en QCM à
trous. **Le même format convient** pour 304, 305, 306, 307, 329, 369 et pour 317, 318 si l'on veut
des modèles neufs ; seule contrainte, le contenu : pas de somme de variables aléatoires (306), pas de
dénombrement par factorielle, sommes Σ écrites mais non manipulées (borne générale).

## 4. Questions pour David

- **Q1 — Variance ou écart type pour la loi de Bernoulli (1043c29e).** Le programme de T_COMP dit
  « écart type σ = √(p(1 − p)) ». Le modèle fait calculer la variance : p = 2/3, V = 2/9. Le garder
  tel quel sous 359, ou lui ajouter une variation « σ = √(2/9) = √2/3 » et retirer celle-ci ?
- **Q2 — Démontrer E(X) = np pour n ⩽ 3 (306).** Le modèle de Tle spé (040b57c3) écrit
  X = X₁ + X₂ + … et additionne les espérances, ce que T_COMP ne fait pas. Je propose un modèle neuf
  par le calcul direct, par exemple pour n = 2 : E = 0 × (1 − p)² + 1 × 2p(1 − p) + 2 × p² = 2p.
  D'accord ?
- **Q3 — « Par calcul » pour la droite de régression (327).** Le BO permet calculatrice, logiciel
  « ou calcul ». Un modèle qui donne les formules a = cov(x, y)/V(x) et b = ȳ − a x̄ dans l'énoncé et
  fait calculer sur 4 points est-il dans le point, ou seulement « a et b lus à la calculatrice » ?
- **Q4 — Ajustement au jugé et méthode de Mayer (3fec6b41).** Ils ne sont pas au programme de T_COMP
  (seulement les moindres carrés) : je ne tague pas ce modèle et j'écris un modèle neuf pour 327.
  D'accord, ou ces deux méthodes sont-elles admises comme « ajustement affine » ?
- **Q5 — Bayes au niveau T_COMP (302).** Les modèles tagués 302 sont de 2de (arbres, tableaux) ;
  aucun n'inverse le conditionnement, alors que c'est l'ajout propre à T_COMP. Ajouter T_COMP à
  69a05f98 (« P_B(A) à partir d'un arbre ») suffit-il, ou veux-tu un modèle « test médical » avec
  sensibilité et spécificité définies dans l'énoncé (habillage, ltc-7) ?
- **Q6 — Déciles d'une série en classes (202).** ltc-5 dit : données en classes → lecture graphique
  seulement. Pour une série de 20 salaires bruts, D1 = 2e valeur (convention des quartiles). Les deux
  formes dans un même modèle (une variation chacune) ?
