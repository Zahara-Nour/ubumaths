---
title: Grands classiques et « Pour aller plus loin » — un chapitre par session
date: 2026-12-24
status: 51 chapitres du lycée écrits le 2026-12-24, 1re spé d'abord ; en cours : 1spe-second-degre, 1spe-derivation, 1spe-exponentielle
---

# Grands classiques : lots pour des sessions en parallèle

Un lot = un chapitre d'un niveau : ses fiches « Grands classiques » et « Pour aller plus loin », en brouillon.
Décisions et cadre : [aller-plus-loin-progress.md](aller-plus-loin-progress.md). **L'ordre du tableau est l'ordre de
priorité.** `pnpm classiques` montre l'état, `pnpm classiques lancer` réserve et ouvre les sessions ; chacune suit la
skill `/classiques-chapitre`. Aucun chapitre en Terminale expertes ni en voie technologique : `/chapitres-niveau` d'abord.

## Règles

1. **Au plus trois lots en cours** (David, 2026-12-24).
2. **Aucun lot ne part sans la liste de son niveau**, `docs/wip/classiques-liste-<niveau>.md`, validée par David. Tant
   qu'elle ne l'est pas, « Notes » commence par « attend » ; à la validation, retirer ce mot pour tout le niveau.
3. **Un classique n'est rangé que dans un chapitre**, tous niveaux confondus : la liste le dit, le script le vérifie.
4. **Un lot = un chantier** : sujet `classiques-<lot>`, worktree `ubumaths-wt-classiques-<lot>`, branche
   `feat/classiques-<lot>`, données dans `data/fiches/classiques-<lot>/`.
5. « Pris par » : vide, `classiques-<lot> (AAAA-MM-JJ)` ou `fait (#PR, AAAA-MM-JJ)`, rien d'autre. Une réservation
   n'existe que poussée.
6. Un chapitre sans matière n'a qu'une fiche, ou aucune : l'écrire dans « Notes » et `fait (aucune fiche, AAAA-MM-JJ)`.

## Lots

| Lot                              | Niveau | Chapitre                                                                                           | Pris par                                   | Notes                        |
| -------------------------------- | ------ | -------------------------------------------------------------------------------------------------- | ------------------------------------------ | ---------------------------- |
| `1spe-suites`                    | 1_SPE  | Modéliser un phénomène discret : les suites                                                        | fait (#4548, 2026-12-24)                   | pilote                       |
| `1spe-second-degre`              | 1_SPE  | Sortir du modèle linéaire : le second degré                                                        | classiques-1spe-second-degre (2026-12-24)  |                              |
| `1spe-derivation`                | 1_SPE  | Mesurer une vitesse de variation : la dérivation                                                   | classiques-1spe-derivation (2026-12-24)    |                              |
| `1spe-exponentielle`             | 1_SPE  | Modéliser un phénomène explosif : la fonction exponentielle                                        | classiques-1spe-exponentielle (2026-12-24) |                              |
| `1spe-trigonometrie`             | 1_SPE  | Prolonger la notion d'angle : la trigonométrie                                                     |                                            |                              |
| `1spe-produit-scalaire`          | 1_SPE  | Calculer angles et longueurs dans tout triangle : le produit scalaire                              |                                            |                              |
| `1spe-geometrie-reperee`         | 1_SPE  | Calculer pour démontrer : la géométrie repérée                                                     |                                            |                              |
| `1spe-probabilites`              | 1_SPE  | Quantifier le hasard : les probabilités                                                            |                                            |                              |
| `tspe-recurrence-limites`        | T_SPE  | Prouver pas à pas, prédire à l'infini : récurrence et limites de suites                            |                                            |                              |
| `tspe-limites-fonctions`         | T_SPE  | Décrire le comportement aux bords : les limites de fonctions                                       |                                            |                              |
| `tspe-continuite`                | T_SPE  | Parcourir sans rupture : la continuité                                                             |                                            |                              |
| `tspe-convexite`                 | T_SPE  | Décrire la courbure d'une courbe : la convexité                                                    |                                            |                              |
| `tspe-logarithme`                | T_SPE  | Ramener l'immense à l'échelle humaine : la fonction logarithme                                     |                                            |                              |
| `tspe-sinus-cosinus`             | T_SPE  | Modéliser un phénomène périodique : sinus et cosinus                                               |                                            |                              |
| `tspe-equations-differentielles` | T_SPE  | Trouver une fonction à partir de sa vitesse de variation : les équations différentielles           |                                            |                              |
| `tspe-integration`               | T_SPE  | Mesurer une aire, mesurer une variation : le calcul intégral                                       |                                            |                              |
| `tspe-denombrement`              | T_SPE  | Compter sans tout énumérer : le dénombrement                                                       |                                            |                              |
| `tspe-loi-binomiale`             | T_SPE  | Prévoir le nombre de succès sur plusieurs essais : la loi binomiale                                |                                            |                              |
| `tspe-grands-nombres`            | T_SPE  | Dompter le hasard à grande échelle : la loi des grands nombres                                     |                                            |                              |
| `tspe-espace-vecteurs`           | T_SPE  | Se repérer et se déplacer dans l'espace : les vecteurs                                             |                                            |                              |
| `tspe-espace-produit-scalaire`   | T_SPE  | Mesurer l'espace : le produit scalaire                                                             |                                            |                              |
| `tspe-espace-equations`          | T_SPE  | De la figure aux calculs : représenter les objets de l'espace par des équations                    |                                            |                              |
| `2de-nombres-reels`              | 2      | Situer et encadrer un nombre : les nombres réels                                                   |                                            | attend la liste de 2de       |
| `2de-multiples-diviseurs`        | 2      | Raisonner sur les entiers : multiples et diviseurs                                                 |                                            | attend la liste de 2de       |
| `2de-calcul-algebrique`          | 2      | Choisir la bonne écriture : le calcul algébrique                                                   |                                            | attend la liste de 2de       |
| `2de-equations`                  | 2      | Trouver toutes les solutions : équations et inéquations                                            |                                            | attend la liste de 2de       |
| `2de-notion-fonction`            | 2      | Décrire une dépendance : la notion de fonction                                                     |                                            | attend la liste de 2de       |
| `2de-variations`                 | 2      | Repérer un maximum : variations et extrémums                                                       |                                            | attend la liste de 2de       |
| `2de-fonctions-reference`        | 2      | Se faire un répertoire de courbes : les fonctions de référence                                     |                                            | attend la liste de 2de       |
| `2de-tableaux-signes`            | 2      | Résoudre en étudiant le signe : les tableaux de signes                                             |                                            | attend la liste de 2de       |
| `2de-vecteurs`                   | 2      | Décrire un déplacement : les vecteurs                                                              |                                            | attend la liste de 2de       |
| `2de-droites`                    | 2      | Décrire une droite par un calcul : les équations de droites                                        |                                            | attend la liste de 2de       |
| `2de-information-chiffree`       | 2      | Mesurer une hausse ou une baisse : l'information chiffrée                                          |                                            | attend la liste de 2de       |
| `2de-statistiques`               | 2      | Comparer deux séries : moyenne, médiane, dispersion                                                |                                            | attend la liste de 2de       |
| `2de-tableaux-croises`           | 2      | Croiser deux caractères : les tableaux croisés                                                     |                                            | attend la liste de 2de       |
| `2de-probabilites`               | 2      | Ne pas se laisser piéger par un test : les probabilités conditionnelles                            |                                            | attend la liste de 2de       |
| `tcomp-suites`                   | T_COMP | Suivre une évolution jusqu'à l'équilibre : les suites                                              |                                            | attend la liste de Tle comp. |
| `tcomp-continuite`               | T_COMP | Résoudre f(x) = k sans formule : continuité et variations                                          |                                            | attend la liste de Tle comp. |
| `tcomp-convexite`                | T_COMP | Décrire la courbure d'une courbe : la convexité                                                    |                                            | attend la liste de Tle comp. |
| `tcomp-logarithme`               | T_COMP | Résoudre quand l'inconnue est en exposant : le logarithme                                          |                                            | attend la liste de Tle comp. |
| `tcomp-primitives`               | T_COMP | Trouver une fonction à partir de sa vitesse de variation : primitives et équations différentielles |                                            | attend la liste de Tle comp. |
| `tcomp-integration`              | T_COMP | Calculer une aire, une moyenne : l'intégration                                                     |                                            | attend la liste de Tle comp. |
| `tcomp-loi-binomiale`            | T_COMP | Prévoir le nombre de succès sur plusieurs essais : la loi binomiale                                |                                            | attend la liste de Tle comp. |
| `tcomp-loi-geometrique`          | T_COMP | Prévoir l'attente du premier succès : la loi géométrique                                           |                                            | attend la liste de Tle comp. |
| `tcomp-lois-densite`             | T_COMP | Modéliser une durée aléatoire : les lois à densité                                                 |                                            | attend la liste de Tle comp. |
| `tcomp-ajustement`               | T_COMP | Chercher une loi dans un nuage de points : l'ajustement                                            |                                            | attend la liste de Tle comp. |
| `1gen-lineaire`                  | 1_GEN  | Ajouter la même quantité : la variation linéaire                                                   |                                            | attend la liste de 1re gén.  |
| `1gen-suites-geometriques`       | 1_GEN  | Évoluer au même taux : les suites géométriques                                                     |                                            | attend la liste de 1re gén.  |
| `1gen-exponentielles`            | 1_GEN  | Évoluer en continu au même taux : les fonctions exponentielles                                     |                                            | attend la liste de 1re gén.  |
| `1gen-second-degre`              | 1_GEN  | Trouver un sommet : les fonctions du second degré                                                  |                                            | attend la liste de 1re gén.  |
| `1gen-ajustement`                | 1_GEN  | Prévoir à partir de données : l'ajustement affine                                                  |                                            | attend la liste de 1re gén.  |
| `1gen-independance`              | 1_GEN  | Répéter une expérience : l'indépendance                                                            |                                            | attend la liste de 1re gén.  |
