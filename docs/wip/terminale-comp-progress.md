# Chantier `terminale-comp` — modèles de chapitre de Terminale maths complémentaires

## Reprendre ici

_Mis à jour le 2026-12-15, après #4117 (Préparations de Terminale) : l'année est complète._

- **État** : chapitres 1 à 10 faits (10 : Lois à densité, 20 séries, `T_COMP-densite.json`, 13 modèles neufs) ·
  **Prochaine action** : aucune ; session « Préparations de Terminale » faite (#4117, journal archivé `docs/archive/wip/prepa-terminale-progress.md`) · **En
  attente de David** : rien · **Pièges en cours** : modèles en `draft`, sans chapitre de classe lié : les séries
  rattachées ne seront publiées nulle part tant qu'une classe n'est pas liée · **Worktree / branche** : aucun
  (journal sur `main`).

---

## Existant (prod, lecture seule, 2026-12-12)

- Un seul modèle de chapitre `T_COMP` : « Le logarithme néperien » (`4d366932`, `draft`, créé le 2026-12-11,
  6 sections, 0 point, 0 série, 0 chapitre lié). Même auteur que les modèles de T_SPE.
- Aucun fichier de séries `scripts/series/chapitres/T_COMP-*.json`.
- Fiches d'exercices déjà faites (hors modèles de chapitre) : « Loi binomiale » et « Loi géométrique »
  (journaux `loi-binomiale-tcomp-progress.md`, `loi-geometrique-tcomp-progress.md`).
- 179 points `T_COMP` non archivés, par rubrique du BO :

| Rubrique                                                 | Points | Premier code |
| -------------------------------------------------------- | ------ | ------------ |
| Vocabulaire ensembliste et logique                       | 2      | TCOMP-201    |
| Thèmes d'étude > Répartition des richesses, inégalités   | 2      | TCOMP-202    |
| Suites numériques, modèles discrets                      | 18     | TCOMP-203    |
| Fonctions : continuité, dérivabilité, limites, repr. gr. | 45     | TCOMP-219    |
| Primitives et équations différentielles                  | 16     | TCOMP-245    |
| Fonctions convexes                                       | 9      | TCOMP-259    |
| Intégration                                              | 22     | TCOMP-266    |
| Lois discrètes                                           | 36     | TCOMP-285    |
| Lois à densité                                           | 18     | TCOMP-308    |
| Statistique à deux variables quantitatives               | 11     | TCOMP-319    |

- Transversaux : TCOMP-201 (n-uplets), TCOMP-330 (produit cartésien) ; TCOMP-202, 331 (déciles, rapport
  interdécile, seuls points tirés d'un thème d'étude).
- BO : 3 h par semaine, neuf thèmes d'étude (au moins six à traiter) qui mettent les contenus en situation ;
  l'ordre est libre.

## Choix de structure (validés le 2026-12-12)

- Rubrique « Fonctions » (45 points) coupée : ch. 2 (limites, continuité, TVI, réciproque, dérivées de
  f(ax+b), e^u, u², études de fonctions, f(x) = k, équation fonctionnelle de exp) et ch. 4 (ln, ln u, seuil
  par ln qⁿ, Briggs).
- Rubrique « Lois discrètes » (36 points) coupée : binomiale (ch. 3 : uniforme, Bernoulli, schéma,
  coefficients, binomiale, intervalle, conditionnelles) et géométrique (ch. 7), comme les deux fiches déjà
  faites ; la géométrique vient après ln (seuils) et près de la loi exponentielle (temps d'attente).
- Thèmes d'étude : pas de chapitre propre, ils donnent les contextes des séries « Problèmes ».
- Transversaux : n-uplets, produit cartésien → ch. 3 ; déciles, rapport interdécile → ch. 5 (statistique
  descriptive ; Lorenz et Gini restent un contexte possible de problème au ch. 9, sans y déplacer de point).

## Découpage validé (2026-12-12)

| #   | Période       | Titre                                                                                              | Contenu du BO                                                                                     | Durée    |
| --- | ------------- | -------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------- | -------- |
| 1   | Sept. – oct.  | Suivre une évolution jusqu'à l'équilibre : les suites                                              | Limites (intuitives), géométriques et leur somme, arithmético-géométriques, uₙ₊₁ = f(uₙ), seuils  | 4 sem.   |
| 2   | Oct. – nov.   | Résoudre f(x) = k sans formule : continuité et variations                                          | Limites, asymptotes, TVI, réciproque, dérivées de composées, f(x) = k ; dichotomie, Newton        | 4,5 sem. |
| 3   | Nov. – déc.   | Prévoir le nombre de succès sur plusieurs essais : la loi binomiale                                | Uniforme, Bernoulli, schéma, coefficients binomiaux, binomiale, intervalle ; n-uplets             | 4 sem.   |
| 4   | Déc. – janv.  | Résoudre quand l'inconnue est en exposant : le logarithme _(modèle existant, renommé)_             | ln réciproque de exp, propriétés, ln u, limites, équations, seuil ; Briggs                        | 3 sem.   |
| 5   | Janv. – févr. | Chercher une loi dans un nuage de points : l'ajustement                                            | Nuage, point moyen, moindres carrés, corrélation, changement de variable ; déciles                | 3 sem.   |
| 6   | Févr.         | Décrire la courbure d'une courbe : la convexité                                                    | Dérivée seconde, convexité, point d'inflexion                                                     | 2 sem.   |
| 7   | Févr. – mars  | Prévoir l'attente du premier succès : la loi géométrique                                           | Loi géométrique, P(X ≤ k), espérance, absence de mémoire                                          | 1,5 sem. |
| 8   | Mars          | Trouver une fonction à partir de sa vitesse de variation : primitives et équations différentielles | Primitives, y′ = ay, y′ = ay + b ; Euler                                                          | 3,5 sem. |
| 9   | Mars – avr.   | Calculer une aire, une moyenne : l'intégration                                                     | Intégrale et aire, Chasles, valeur moyenne, ∫ₐˣ f, primitives ; rectangles, trapèzes, Monte-Carlo | 4 sem.   |
| 10  | Avr. – mai    | Modéliser une durée aléatoire : les lois à densité                                                 | Densité, répartition, espérance et variance, uniforme sur [a, b], exponentielle                   | 3,5 sem. |

Environ 33 semaines.

Raisons de l'ordre : suites en ouverture (reprise de 1re spé, modèles d'évolution) ; ch. 2 avant ln (TVI,
réciproque) ; binomiale intercalée dans l'analyse ; ln avant la statistique (ajustement exponentiel par
changement de variable) et avant la loi géométrique (seuils) ; statistique en février et pas en fin d'année
(sinon sacrifiée) ; convexité après les études de fonctions ; primitives avant intégrales, intégrales avant
lois à densité ; géométrique puis exponentielle (temps d'attente).

Raisons des titres : ch. 1 l'équilibre = limite des arithmético-géométriques, cœur du chapitre ; ch. 2 ce que
l'élève fait du TVI et des variations (pas un catalogue) ; ch. 3, 6, 8 titres de T_SPE (une notion, un titre) ;
ch. 4 en complémentaires, ln sert surtout à résoudre (seuils, qⁿ), « l'échelle humaine » est l'angle de la
spécialité ; ch. 7 écho du ch. 3 ; ch. 9 la valeur moyenne pèse plus qu'en spécialité ; ch. 10 prolonge le
ch. 7 (durée d'attente → loi exponentielle).

## Création en prod (2026-12-12)

Script SQL passé par David dans l'éditeur de Supabase (une transaction) : renommage du modèle « Le logarithme
néperien » (rang 4) et 9 modèles `draft`, `grades = {T_COMP}`, auteur = celui des modèles de T_SPE,
`created_at` = 2026-12-12 12:00:00 UTC + rang en secondes, 6 sections chacun. Relu en lecture seule : 10
modèles dans l'ordre, 6 sections chacun, titres exacts.

| #   | Id         | #   | Id         |
| --- | ---------- | --- | ---------- |
| 1   | `86b908f8` | 6   | `303246f0` |
| 2   | `d6391a1e` | 7   | `d9e62784` |
| 3   | `3d30a181` | 8   | `2032997d` |
| 4   | `4d366932` | 9   | `9fc8063d` |
| 5   | `032b7a56` | 10  | `f8f6c2af` |

## Chapitres de l'année (suivi pour `/series-chapitre`)

Le skill prend ici le premier chapitre non coché, dans l'ordre. Une session propre par chapitre.

| #   | Modèle de chapitre (titre court) | Séries                                          | Chantier                   |
| --- | -------------------------------- | ----------------------------------------------- | -------------------------- |
| 1   | Suites                           | ✅ 23 séries (#3929), `T_COMP-suites.json`      | `series-tcomp-suites`      |
| 2   | Continuité et variations         | ✅ 38 séries (#3955), `T_COMP-continuite.json`  | `series-tcomp-continuite`  |
| 3   | Loi binomiale                    | ✅ 34 séries (#3995), `T_COMP-binomiale.json`   | `series-tcomp-binomiale`   |
| 4   | Logarithme                       | ✅ 30 séries (#4021), `T_COMP-logarithme.json`  | `series-tcomp-logarithme`  |
| 5   | Ajustement                       | ✅ 29 séries (#4046), `T_COMP-ajustement.json`  | `series-tcomp-ajustement`  |
| 6   | Convexité                        | ✅ 10 séries, `T_COMP-convexite.json`           | `series-tcomp-convexite`   |
| 7   | Loi géométrique                  | ✅ 13 séries (#4069), `T_COMP-geometrique.json` | `series-tcomp-geometrique` |
| 8   | Primitives et équa. diff.        | ✅ 22 séries (#4079), `T_COMP-equa-diff.json`   | `series-tcomp-equa-diff`   |
| 9   | Intégration                      | ✅ 24 séries (#4099), `T_COMP-integration.json` | `series-tcomp-integration` |
| 10  | Lois à densité                   | ✅ 20 séries (#4111), `T_COMP-densite.json`     | `series-tcomp-densite`     |

## Répartition des points du programme entre les chapitres (validée par David le 2026-12-12)

179 points `T_COMP` en prod. **Règle par défaut : la rubrique du BO donne le chapitre** (Suites → 1,
Fonctions → 2, Lois discrètes → 3, Statistique à deux variables → 5, Convexes → 6, Primitives → 8,
Intégration → 9, Lois à densité → 10). Exceptions :

| Points                                                                               | Rubrique du BO            | Chapitre | Raison                  |
| ------------------------------------------------------------------------------------ | ------------------------- | -------- | ----------------------- |
| TCOMP-224, 225, 226, 227, 338, 342, 236, 238, 345, 239, 240, 346, 241, 242, 244 (ln) | Fonctions                 | 4        | rubrique coupée         |
| TCOMP-293, 364, 365, 366, 294, 368, 298, 301, 307 (loi géométrique)                  | Lois discrètes            | 7        | rubrique coupée         |
| TCOMP-201 n-uplets · TCOMP-330 produit cartésien                                     | Vocabulaire               | 3        | schéma de Bernoulli     |
| TCOMP-202 déciles · TCOMP-331 rapport interdécile                                    | Répartition des richesses | 5        | statistique descriptive |

Par chapitre : 18/30/29/15/13/9/9/16/22/18. Migration `20261212202914_chapter_template_points_tcomp.sql`
(#3916), `security-auditor` sans finding bloquant.

Points laissés dans leur rubrique malgré un lien avec un autre chapitre (à citer, pas à recompter) :
TCOMP-300 (espérance des lois précédentes, géométrique comprise) au ch. 3, réinvestie au ch. 7 ; TCOMP-232
(allure des courbes de référence, ln compris) au ch. 2 ; TCOMP-218 (valeurs approchées de π, ln 2, √2) au
ch. 1 ; TCOMP-317, 318 (simulations) au ch. 10 ; TCOMP-347 (démonstration de la dérivée de exp u) au ch. 2.

## Préparations à revoir

Une ligne par chapitre fait : prérequis retenus, niveaux antérieurs encore incomplets, date.

| Chapitre                     | Prérequis mis en Préparation                                                                                                                                                                                                                                                                                                                                                                                                  | À revoir quand                                                                                                                                                                                                                                                                                                       |
| ---------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1. Suites                    | 1 série neuve de modèles de 1re spé (`niveauxPreparation: ["1_SPE"]`, validée par David le 2026-12-13) : « Suites géométriques (rappels de 1re) » — terme général, évolution en pourcentage, somme des termes, seuil lu dans un tableau (10 questions)                                                                                                                                                                        | Clos le 2026-12-15 (`prepa-terminale-progress.md`) : relèvent de la Tle, pas de la 1re ; méthode du seuil de 1re spé ajoutée en tête                                                                                                                                                                                 |
| 2. Continuité et variations  | 1 série de modèles de 1re spé (`niveauxPreparation: ["1_SPE"]`, validée par David le 2026-12-13) : « Dérivées et variations (rappels de 1re) » — calculer une dérivée, dérivée d'un produit, du signe de f′ au sens de variation, f′ trinôme, maximum local (10 questions)                                                                                                                                                    | Rien d'incomplet en 1re spé pour ce chapitre ; ln (ch. 4) écarté des modèles empruntés par les variations retenues                                                                                                                                                                                                   |
| 3. Loi binomiale             | 1 série de modèles de 1re spé (`niveauxPreparation: ["1_SPE"]`, validée par David le 2026-12-13) : « Variables aléatoires et espérance (rappels de 1re) » — formule de l'espérance, espérance à partir de la loi et d'un énoncé, vrai ou faux, interpréter, méthode en étapes (10 questions)                                                                                                                                  | Rien d'incomplet en 1re spé pour ce chapitre ; arbres et probabilités conditionnelles repris dans la partie 3 (modèles de 2de et 1re spé), pas en Préparation                                                                                                                                                        |
| 4. Logarithme                | 1 série de modèles de 1re spé (`niveauxPreparation: ["1_SPE"]`, validée par David le 2026-12-13) : « La fonction exponentielle (rappels de 1re) » — propriétés algébriques de exp, sens de variation, courbe, eᵘ = eᵛ et eᵘ < eᶜ (10 questions)                                                                                                                                                                               | Rien d'incomplet en 1re spé pour ce chapitre                                                                                                                                                                                                                                                                         |
| 5. Ajustement                | 1 série de modèles de 2de (`niveauxPreparation: ["2"]`, validée par David le 2026-12-13) : « Droites et indicateurs (rappels de 2de) » — pente par deux points, équation réduite, fonction affine par deux images, modéliser par une fonction affine, moyenne (linéarité, ajout d'une valeur), interpréter un quartile (10 questions)                                                                                         | Rien d'incomplet en 2de pour ce chapitre ; ouverte par la carte de 2de « Cours : moyenne, linéarité et ajout d'une valeur » (`aa37aa1c`, 2026-12-15, chantier `series-seconde-statistiques`) ; 6 cases de la Préparation et des emprunts gardent moins de trois erreurs prévues (journal du chantier, « Lot écrit ») |
| 6. Convexité                 | 1 série de modèles de 1re spé (`niveauxPreparation: ["1_SPE"]`, validée par David le 2026-12-14) : « Sécantes, tangentes et variations (rappels de 1re) » — pente d'une sécante, nombre dérivé et pente de la tangente, équation de la tangente (cours puis calcul), signe de f′ et variations, lire f′(a) sur un graphique, variations lues sur la courbe de f′ (9 questions, Cours en tête)                                 | Rien d'incomplet en 1re spé pour ce chapitre                                                                                                                                                                                                                                                                         |
| 7. Loi géométrique           | 1 série de modèles de 2de et de 1re spé (`niveauxPreparation: ["2", "1_SPE"]`, validée par David le 2026-12-14) : « Probabilités conditionnelles et épreuves répétées (rappels) » — définition de P_A(B), vrai ou faux, formule du produit, chemin d'épreuves indépendantes, « n − 1 échecs puis un succès », « au moins un succès » (9 questions)                                                                            | Rien d'incomplet en 2de ni en 1re spé pour ce chapitre                                                                                                                                                                                                                                                               |
| 8. Primitives et équa. diff. | 1 série de modèles de 1re spé (`niveauxPreparation: ["1_SPE"]`, validée par David le 2026-12-14) : « Dériver pour reconnaître une primitive (rappels de 1re) » — dérivées usuelles, de exp et de e^(at) (cartes en tête), dériver un polynôme, e^(ax+b), a e^(kx) + b, fonction de dérivée nulle constante (10 questions)                                                                                                     | Rien d'incomplet en 1re spé pour ce chapitre                                                                                                                                                                                                                                                                         |
| 9. Intégration               | 1 série de modèles de 5e et de 1re spé (`niveauxPreparation: ["5", "1_SPE"]`, validée par David le 2026-12-14) : « Aires des figures usuelles (rappels) » — aire d'un triangle rectangle, d'un triangle, figures composées en ajoutant et en retranchant (5e), Monte-Carlo de l'aire sous la parabole (1re spé) (10 questions)                                                                                                | Aucun modèle publié d'aire du trapèze au collège : l'ajouter en tête quand il existera                                                                                                                                                                                                                               |
| 10. Lois à densité           | 1 série de modèles de 1re spé (`niveauxPreparation: ["1_SPE"]`, validée par David le 2026-12-15) : « Loi, variance et écart type (rappels de 1re) » — la somme des probabilités vaut 1, P(X > a) = 1 − P(X ⩽ a), formules de V et σ, vrai ou faux, variance à partir de la loi, écart type exact (10 questions) ; l'espérance discrète est déjà en Préparation du ch. 3, les intégrales (ch. 9) sont reprises dans les séries | Rien d'incomplet en 1re spé pour ce chapitre                                                                                                                                                                                                                                                                         |

**2026-12-13 : la 1re spé est complète** (séries des 8 chapitres faites, journal `premiere-spe-progress.md`). Relu
d'après la nouvelle étape de `/series-chapitre` § 6 :

- Manque toujours là (recherche par titre en prod, aucun modèle publié de 1re spé) : ch. 1, suites
  arithmético-géométriques et uₙ₊₁ = f(uₙ).
- Gain possible sur toutes les Préparations faites avant : y mettre en tête les Cours et Méthodes de 1re spé écrits
  depuis (outil n° 123, `completer-serie`, livré par #4003 le 2026-12-13 ; jamais à la main dans l'appli).
- Prévu (recommandation validée par David le 2026-12-13) : rien tout de suite ; les chapitres restants puisent dans
  la 1re spé complète ; après l'outil n° 123, une session courte « Préparations de Terminale » (Tle spé et Tle comp.
  ensemble) : Cours de 1re spé en tête des Préparations faites, et petit lot de modèles de 1re spé proposé pour les
  manques ci-dessus.
- **Fait le 2026-12-15** (journal `prepa-terminale-progress.md`, phase 0 validée par David) : Cours, méthodes et
  cartes de 1re spé ajoutés en tête de 15 Préparations (12 Tle spé, 3 Tle comp.) ; aucun modèle neuf, les manques
  restants relevant de la Tle.
