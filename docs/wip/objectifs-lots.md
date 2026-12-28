---
title: Objectifs des chapitres — un chapitre par session
date: 2026-12-27
status: 111 chapitres, 10 faits ; en cours : aucun
---

# Objectifs des chapitres : lots pour des sessions en parallèle

Un lot = un chapitre d'un niveau : ses objectifs, leurs modèles « M'entraîner » et « Me tester », le retrait des séries
en double. Décisions et pilote : [objectifs-chapitre-progress.md](objectifs-chapitre-progress.md). `pnpm objectifs <niveau>`
montre l'état ; `pnpm objectifs lancer <niveau>` réserve les prochains chapitres et ouvre leurs sessions ; chacune suit la
skill `/objectifs-chapitre`. **Dans un niveau, l'ordre du tableau est l'ordre de l'année.**

## Règles

1. **Au plus trois lots en cours**, tous niveaux confondus (comme les classiques ; `MAX_EN_COURS` dans
   `scripts/objectifs/logique.ts`).
2. **Un lot = un chantier** : sujet `objectifs-<lot>`, worktree `ubumaths-wt-objectifs-<lot>`, branche
   `feat/objectifs-<lot>`, journal `docs/wip/objectifs-<lot>-progress.md`.
3. « Pris par » : vide, `objectifs-<lot> (AAAA-MM-JJ)` ou `fait (#PR, AAAA-MM-JJ)`, rien d'autre. Une réservation
   n'existe que poussée. Lot abandonné : revider la case.
4. « Notes » : le fichier des séries (`scripts/series/chapitres/`), le modèle de chapitre, ses classes liées. Des notes qui
   commencent par « attend » retiennent le lot.

## Lots

| Lot                                 | Niveau | Chapitre                                                                                           | Pris par                 | Notes                                                 |
| ----------------------------------- | ------ | -------------------------------------------------------------------------------------------------- | ------------------------ | ----------------------------------------------------- |
| `1spe-second-degre`                 | 1_SPE  | Sortir du modèle linéaire : le second degré                                                        | fait (#4739, 2026-12-27) | `1_SPE-second-degre` · `0be4f7e7` · pilote            |
| `1spe-suites`                       | 1_SPE  | Modéliser un phénomène discret : les suites                                                        | fait (#4760, 2026-12-28) | `1_SPE-suites` · `8a9cb8f3` · 2 classes               |
| `1spe-derivation`                   | 1_SPE  | Mesurer une vitesse de variation : la dérivation                                                   | fait (#4762, 2026-12-28) | `1_SPE-derivation` · `ce84363c`                       |
| `1spe-quantifier-le-hasard`         | 1_SPE  | Quantifier le hasard : les probabilités                                                            | fait (#4758, 2026-12-28) | `1_SPE-quantifier-le-hasard` · `c7546180` · 2 classes |
| `1spe-trigonometrie`                | 1_SPE  | Prolonger la notion d'angle : la trigonométrie                                                     |                          | `1_SPE-trigonometrie` · `fe5096cf`                    |
| `1spe-fonction-exponentielle`       | 1_SPE  | Modéliser un phénomène explosif : la fonction exponentielle                                        |                          | `1_SPE-fonction-exponentielle` · `e1405a47`           |
| `1spe-produit-scalaire`             | 1_SPE  | Calculer angles et longueurs dans tout triangle : le produit scalaire                              |                          | `1_SPE-produit-scalaire` · `62cbc583`                 |
| `1spe-geometrie-reperee`            | 1_SPE  | Calculer pour démontrer : la géométrie repérée                                                     |                          | `1_SPE-geometrie-reperee` · `aa4c302c`                |
| `tspe-suites`                       | T_SPE  | Prouver pas à pas, prédire à l'infini : récurrence et limites de suites                            | fait (#4775, 2026-12-28) | `T_SPE-suites` · `fa176f0d`                           |
| `tspe-denombrement`                 | T_SPE  | Compter sans tout énumérer : le dénombrement                                                       | fait (#4776, 2026-12-28) | `T_SPE-denombrement` · `7fdfdb25`                     |
| `tspe-limites-de-fonctions`         | T_SPE  | Décrire le comportement aux bords : les limites de fonctions                                       | fait (#4772, 2026-12-28) | `T_SPE-limites-de-fonctions` · `d3215410`             |
| `tspe-vecteurs-de-l-espace`         | T_SPE  | Se repérer et se déplacer dans l'espace : les vecteurs                                             | fait (#4790, 2026-12-28) | `T_SPE-vecteurs-de-l-espace` · `504c0704`             |
| `tspe-convexite`                    | T_SPE  | Décrire la courbure d'une courbe : la convexité                                                    | fait (#4786, 2026-12-28) | `T_SPE-convexite` · `05e90f1f`                        |
| `tspe-continuite`                   | T_SPE  | Parcourir sans rupture : la continuité                                                             | fait (#4787, 2026-12-28) | `T_SPE-continuite` · `361aad6a`                       |
| `tspe-logarithme`                   | T_SPE  | Ramener l'immense à l'échelle humaine : la fonction logarithme                                     |                          | `T_SPE-logarithme` · `2012a7dd`                       |
| `tspe-produit-scalaire`             | T_SPE  | Mesurer l'espace : le produit scalaire                                                             |                          | `T_SPE-produit-scalaire` · `88ac2990`                 |
| `tspe-binomiale`                    | T_SPE  | Prévoir le nombre de succès sur plusieurs essais : la loi binomiale                                |                          | `T_SPE-binomiale` · `9af1f828`                        |
| `tspe-equations-espace`             | T_SPE  | De la figure aux calculs : représenter les objets de l'espace par des équations                    |                          | `T_SPE-equations-espace` · `fa1c9ed9`                 |
| `tspe-trigo`                        | T_SPE  | Modéliser un phénomène périodique : sinus et cosinus                                               |                          | `T_SPE-trigo` · `f5d83082`                            |
| `tspe-equa-diff`                    | T_SPE  | Trouver une fonction à partir de sa vitesse de variation : les équations différentielles           |                          | `T_SPE-equa-diff` · `31099b4b`                        |
| `tspe-integrales`                   | T_SPE  | Mesurer une aire, mesurer une variation : le calcul intégral                                       |                          | `T_SPE-integrales` · `4ecf0a50`                       |
| `tspe-grands-nombres`               | T_SPE  | Dompter le hasard à grande échelle : la loi des grands nombres                                     |                          | `T_SPE-grands-nombres` · `ca3db65f`                   |
| `tcomp-suites`                      | T_COMP | Suivre une évolution jusqu'à l'équilibre : les suites                                              |                          | `T_COMP-suites` · `86b908f8`                          |
| `tcomp-continuite`                  | T_COMP | Résoudre f(x) = k sans formule : continuité et variations                                          |                          | `T_COMP-continuite` · `d6391a1e`                      |
| `tcomp-binomiale`                   | T_COMP | Prévoir le nombre de succès sur plusieurs essais : la loi binomiale                                |                          | `T_COMP-binomiale` · `3d30a181`                       |
| `tcomp-logarithme`                  | T_COMP | Résoudre quand l'inconnue est en exposant : le logarithme                                          |                          | `T_COMP-logarithme` · `4d366932`                      |
| `tcomp-ajustement`                  | T_COMP | Chercher une loi dans un nuage de points : l'ajustement                                            |                          | `T_COMP-ajustement` · `032b7a56`                      |
| `tcomp-convexite`                   | T_COMP | Décrire la courbure d'une courbe : la convexité                                                    |                          | `T_COMP-convexite` · `303246f0`                       |
| `tcomp-geometrique`                 | T_COMP | Prévoir l'attente du premier succès : la loi géométrique                                           |                          | `T_COMP-geometrique` · `d9e62784`                     |
| `tcomp-equa-diff`                   | T_COMP | Trouver une fonction à partir de sa vitesse de variation : primitives et équations différentielles |                          | `T_COMP-equa-diff` · `2032997d`                       |
| `tcomp-integration`                 | T_COMP | Calculer une aire, une moyenne : l'intégration                                                     |                          | `T_COMP-integration` · `9fc8063d`                     |
| `tcomp-densite`                     | T_COMP | Modéliser une durée aléatoire : les lois à densité                                                 |                          | `T_COMP-densite` · `f8f6c2af`                         |
| `1gen-variation-lineaire`           | 1_GEN  | Ajouter la même quantité : la variation linéaire                                                   |                          | `1_GEN-variation-lineaire` · `33488b06`               |
| `1gen-ajustement`                   | 1_GEN  | Prévoir à partir de données : l'ajustement affine                                                  |                          | `1_GEN-ajustement` · `d2bf309e`                       |
| `1gen-second-degre`                 | 1_GEN  | Trouver un sommet : les fonctions du second degré                                                  |                          | `1_GEN-second-degre` · `3c92b11e`                     |
| `1gen-geometriques`                 | 1_GEN  | Évoluer au même taux : les suites géométriques                                                     |                          | `1_GEN-geometriques` · `c26b9e6b`                     |
| `1gen-independance`                 | 1_GEN  | Répéter une expérience : l'indépendance                                                            |                          | `1_GEN-independance` · `2410d7cc`                     |
| `1gen-exponentielles`               | 1_GEN  | Évoluer en continu au même taux : les fonctions exponentielles                                     |                          | `1_GEN-exponentielles` · `3962d3c0`                   |
| `2de-nombres-reels`                 | 2      | Situer et encadrer un nombre : les nombres réels                                                   |                          | `2-nombres-reels` · `ce0c5746`                        |
| `2de-notion-de-fonction`            | 2      | Décrire une dépendance : la notion de fonction                                                     |                          | `2-notion-de-fonction` · `cba078c0`                   |
| `2de-multiples-et-diviseurs`        | 2      | Raisonner sur les entiers : multiples et diviseurs                                                 |                          | `2-multiples-et-diviseurs` · `f7cfea35`               |
| `2de-calcul-algebrique`             | 2      | Choisir la bonne écriture : le calcul algébrique                                                   |                          | `2-calcul-algebrique` · `b84ee4d9`                    |
| `2de-information-chiffree`          | 2      | Mesurer une hausse ou une baisse : l'information chiffrée                                          |                          | `2-information-chiffree` · `35bbd2f5`                 |
| `2de-vecteurs`                      | 2      | Décrire un déplacement : les vecteurs                                                              |                          | `2-vecteurs` · `9eb23326`                             |
| `2de-equations-inequations`         | 2      | Trouver toutes les solutions : équations et inéquations                                            |                          | `2-equations-inequations` · `4b91988c`                |
| `2de-variations-extremums`          | 2      | Repérer un maximum : variations et extrémums                                                       |                          | `2-variations-extremums` · `c7424f00`                 |
| `2de-statistiques`                  | 2      | Comparer deux séries : moyenne, médiane, dispersion                                                |                          | `2-statistiques` · `ed666574`                         |
| `2de-fonctions-de-reference`        | 2      | Se faire un répertoire de courbes : les fonctions de référence                                     |                          | `2-fonctions-de-reference` · `aef53772`               |
| `2de-droites`                       | 2      | Décrire une droite par un calcul : les équations de droites                                        |                          | `2-droites` · `468e3166`                              |
| `2de-tableaux-de-signes`            | 2      | Résoudre en étudiant le signe : les tableaux de signes                                             |                          | `2-tableaux-de-signes` · `c68283e0`                   |
| `2de-tableaux-croises`              | 2      | Croiser deux caractères : les tableaux croisés                                                     |                          | `2-tableaux-croises` · `2bd7ed41`                     |
| `2de-probabilites`                  | 2      | Ne pas se laisser piéger par un test : les probabilités conditionnelles                            |                          | `2-probabilites` · `bdd185ce`                         |
| `3e-fractions`                      | 3      | Simplifier pour mieux calculer : les fractions                                                     |                          | `3-fractions` · `87b2f192`                            |
| `3e-puissances`                     | 3      | Écrire l'infiniment grand et petit : les puissances                                                |                          | `3-puissances` · `b2604d73`                           |
| `3e-thales`                         | 3      | Calculer une longueur inaccessible : le théorème de Thalès                                         |                          | `3-thales` · `983853af`                               |
| `3e-calcul-litteral`                | 3      | Choisir la bonne écriture : développer et factoriser                                               |                          | `3-calcul-litteral` · `c2d943de`                      |
| `3e-fonctions`                      | 3      | Décrire une dépendance : la notion de fonction                                                     |                          | `3-fonctions` · `c6382096`                            |
| `3e-statistiques`                   | 3      | Résumer une série : médiane et quartiles                                                           |                          | `3-statistiques` · `927de39e`                         |
| `3e-fonctions-lineaires`            | 3      | Modéliser la proportionnalité : les fonctions linéaires                                            |                          | `3-fonctions-lineaires` · `71427326`                  |
| `3e-equations`                      | 3      | Trouver toutes les solutions : équations et inéquations                                            |                          | `3-equations` · `d5d46267`                            |
| `3e-vecteurs`                       | 3      | Décrire un glissement : translations et vecteurs                                                   |                          | `3-vecteurs` · `8a50c265`                             |
| `3e-fonctions-affines`              | 3      | Lire une droite : les fonctions affines                                                            |                          | `3-fonctions-affines` · `112d8ebb`                    |
| `3e-trigonometrie`                  | 3      | Relier angles et longueurs : la trigonométrie                                                      |                          | `3-trigonometrie` · `79ca9a2d`                        |
| `3e-racine-carree`                  | 3      | Résoudre x² = a : racine carrée et fonction carré                                                  |                          | `3-racine-carree` · `4cdc72a5`                        |
| `3e-probabilites`                   | 3      | Simuler pour prévoir : les probabilités                                                            |                          | `3-probabilites` · `6ea00eac`                         |
| `3e-espace`                         | 3      | Couper un solide : la sphère et les sections                                                       |                          | `3-espace` · `6bb6a024`                               |
| `4e-relatifs`                       | 4      | Prévoir le signe : multiplier et diviser les relatifs                                              |                          | `4-relatifs` · `d309350c`                             |
| `4e-fractions`                      | 4      | Prendre une part d'une part : multiplier des fractions                                             |                          | `4-fractions` · `9a4fc290`                            |
| `4e-translation`                    | 4      | Faire glisser une figure : la translation                                                          |                          | `4-translation` · `4d905b7d`                          |
| `4e-inverse`                        | 4      | Diviser par une fraction : l'inverse                                                               |                          | `4-inverse` · `b2e6aae7`                              |
| `4e-puissances`                     | 4      | Abréger un produit répété : les puissances                                                         |                          | `4-puissances` · `d1d3ccc6`                           |
| `4e-programmes`                     | 4      | Suivre et remonter un calcul : les programmes de calcul                                            |                          | `4-programmes` · `b95ee0da`                           |
| `4e-pythagore`                      | 4      | Calculer une longueur dans un triangle rectangle : le théorème de Pythagore                        |                          | `4-pythagore` · `a0cd90ae`                            |
| `4e-calcul-litteral`                | 4      | Transformer une expression : développer et factoriser                                              |                          | `4-calcul-litteral` · `80ac6ea5`                      |
| `4e-statistiques`                   | 4      | Comparer des séries : moyenne, médiane, étendue                                                    |                          | `4-statistiques` · `8aac489a`                         |
| `4e-equations`                      | 4      | Trouver l'inconnue : les équations du premier degré                                                |                          | `4-equations` · `3e0374bf`                            |
| `4e-milieux`                        | 4      | Démontrer avec les milieux : droite des milieux et cercle circonscrit                              |                          | `4-milieux` · `202454c5`                              |
| `4e-ratios`                         | 4      | Comparer par un rapport : ratios et grandeurs quotients                                            |                          | `4-ratios` · `526e6420`                               |
| `4e-pourcentages`                   | 4      | Faire évoluer une quantité : les pourcentages                                                      |                          | `4-pourcentages` · `15d159d6`                         |
| `4e-probabilites`                   | 4      | Calculer ses chances : les probabilités                                                            |                          | `4-probabilites` · `6cd052a2`                         |
| `4e-espace`                         | 4      | Construire en pointe : pyramides et cônes                                                          |                          | `4-espace` · `c29f19a2`                               |
| `5e-priorites-operatoires`          | 5      | Calculer dans le bon ordre : les priorités opératoires                                             |                          | `5-priorites-operatoires` · `408d79e6`                |
| `5e-nombres-relatifs`               | 5      | Aller sous zéro : les nombres relatifs                                                             |                          | `5-nombres-relatifs` · `da401496`                     |
| `5e-symetrie-centrale`              | 5      | Faire un demi-tour : la symétrie centrale                                                          |                          | `5-symetrie-centrale` · `c1265c44`                    |
| `5e-relatifs-calculs`               | 5      | Calculer sous zéro : additionner et soustraire des relatifs                                        |                          | `5-relatifs-calculs` · `14fc8659`                     |
| `5e-multiples-et-diviseurs`         | 5      | Tester une division sans la poser : multiples et diviseurs                                         |                          | `5-multiples-et-diviseurs` · `b1e8fdbd`               |
| `5e-triangles`                      | 5      | Prouver avec les angles : les triangles                                                            |                          | `5-triangles` · `d54c9a30`                            |
| `5e-fractions`                      | 5      | Ajouter des parts différentes : les fractions                                                      |                          | `5-fractions` · `9fdd8984`                            |
| `5e-proportionnalite`               | 5      | Raisonner sur des parts : proportionnalité et pourcentages                                         |                          | `5-proportionnalite` · `a703e2b8`                     |
| `5e-parallelogrammes`               | 5      | Reconnaître un quadrilatère : les parallélogrammes                                                 |                          | `5-parallelogrammes` · `deb56f6d`                     |
| `5e-puissances`                     | 5      | Écrire un produit répété : carrés et cubes                                                         |                          | `5-puissances` · `6d31ea5a`                           |
| `5e-calcul-litteral`                | 5      | Écrire une règle pour tous les nombres : le calcul littéral                                        |                          | `5-calcul-litteral` · `f9a03ec7`                      |
| `5e-statistiques`                   | 5      | Résumer des données et prévoir le hasard : statistiques et probabilités                            |                          | `5-statistiques` · `033b3463`                         |
| `5e-equations`                      | 5      | Trouver le nombre inconnu : les équations                                                          |                          | `5-equations` · `808c66f8`                            |
| `5e-fonctions`                      | 5      | Relier deux grandeurs : la notion de fonction                                                      |                          | `5-fonctions` · `8637466b`                            |
| `5e-volumes`                        | 5      | Mesurer ce que contient un solide : les volumes                                                    |                          | `5-volumes` · `e8148409`                              |
| `6e-nombres-decimaux`               | 6      | Écrire plus précis que l'unité : les nombres décimaux                                              |                          | `6-nombres-decimaux` · `43097a09`                     |
| `6e-operations-sur-les-decimaux`    | 6      | Prévoir avant de calculer : opérations sur les décimaux                                            |                          | `6-operations-sur-les-decimaux` · `e4e551f6`          |
| `6e-cercle`                         | 6      | Tracer à distance égale : le cercle                                                                |                          | `6-cercle` · `8f1859d2`                               |
| `6e-division`                       | 6      | Faire des parts égales : la division                                                               |                          | `6-division` · `b4817adc`                             |
| `6e-fractions`                      | 6      | Mesurer ce qui ne tombe pas juste : les fractions                                                  |                          | `6-fractions` · `7ee146b4`                            |
| `6e-angles`                         | 6      | Mesurer une ouverture : les angles                                                                 |                          | `6-angles` · `8a3f30d6`                               |
| `6e-proportionnalite`               | 6      | Passer d'une quantité à l'autre : la proportionnalité                                              |                          | `6-proportionnalite` · `11034122`                     |
| `6e-fractions-et-pourcentages`      | 6      | Calculer une part : fractions et pourcentages                                                      |                          | `6-fractions-et-pourcentages` · `5a022c1f`            |
| `6e-mediatrice-et-symetrie-axiale`  | 6      | Construire en miroir : médiatrice et symétrie axiale                                               |                          | `6-mediatrice-et-symetrie-axiale` · `83723d23`        |
| `6e-perimetres-et-aires`            | 6      | Faire le tour et couvrir : périmètres et aires                                                     |                          | `6-perimetres-et-aires` · `d0300d34`                  |
| `6e-nombre-cache-schemas-et-motifs` | 6      | Trouver le nombre caché : schémas en barre et motifs                                               |                          | `6-nombre-cache-schemas-et-motifs` · `86186bbc`       |
| `6e-triangles`                      | 6      | Calculer un angle sans le mesurer : les triangles                                                  |                          | `6-triangles` · `87350288`                            |
| `6e-horaires-et-durees`             | 6      | Organiser son temps : horaires et durées                                                           |                          | `6-horaires-et-durees` · `4d84b36f`                   |
| `6e-donnees-et-probabilites`        | 6      | Mesurer la chance : données et probabilités                                                        |                          | `6-donnees-et-probabilites` · `f6b65087`              |
| `6e-cubes-et-volumes`               | 6      | Voir dans l'espace : cubes et volumes                                                              |                          | `6-cubes-et-volumes` · `b613d126`                     |
