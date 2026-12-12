# Chantier `terminale-comp` — modèles de chapitre de Terminale maths complémentaires

## Reprendre ici

_Mis à jour le 2026-12-12, découpage validé._

- **État** : 10 modèles `T_COMP` créés en prod et relus ; répartition des points proposée · **Prochaine
  action** : migration de répartition (worktree, PR) · **En attente de David** : validation 2 (répartition)
  · **Pièges en cours** : modèles en `draft`, sans chapitre lié · **Worktree / branche** : aucun (journal sur `main`).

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
