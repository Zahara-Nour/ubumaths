---
title: Grands classiques et « Pour aller plus loin » — un chapitre par session
date: 2026-12-24
status: 51 chapitres du lycée écrits le 2026-12-24, 1re spé d'abord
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

| Lot                              | Niveau | Chapitre                                                                                           | Pris par                                               | Notes                  |
| -------------------------------- | ------ | -------------------------------------------------------------------------------------------------- | ------------------------------------------------------ | ---------------------- |
| `1spe-suites`                    | 1_SPE  | Modéliser un phénomène discret : les suites                                                        | fait (#4548, 2026-12-24)                               | pilote                 |
| `1spe-second-degre`              | 1_SPE  | Sortir du modèle linéaire : le second degré                                                        | fait (#4570, 2026-12-25)                               | `9e622aeb`, `30fbafc7` |
| `1spe-derivation`                | 1_SPE  | Mesurer une vitesse de variation : la dérivation                                                   | fait (#4572, 2026-12-25)                               | `2f48f273`, `b84af817` |
| `1spe-exponentielle`             | 1_SPE  | Modéliser un phénomène explosif : la fonction exponentielle                                        | fait (#4571, 2026-12-25)                               | `61326d4f`, `94f717ef` |
| `1spe-trigonometrie`             | 1_SPE  | Prolonger la notion d'angle : la trigonométrie                                                     | fait (#4579, 2026-12-25)                               | `0e6c5db7`, `354947db` |
| `1spe-produit-scalaire`          | 1_SPE  | Calculer angles et longueurs dans tout triangle : le produit scalaire                              | fait (#4581, 2026-12-25)                               | `3bcbdb27`, `133e7a08` |
| `1spe-geometrie-reperee`         | 1_SPE  | Calculer pour démontrer : la géométrie repérée                                                     | fait (#4583, 2026-12-25)                               | `27d7397c`, `d2b8aaa4` |
| `1spe-probabilites`              | 1_SPE  | Quantifier le hasard : les probabilités                                                            | fait (#4587, 2026-12-25)                               | `5e79aafd`, `c41ccbd2` |
| `tspe-recurrence-limites`        | T_SPE  | Prouver pas à pas, prédire à l'infini : récurrence et limites de suites                            | fait (#4588, 2026-12-25)                               | `0a8d5d40`, `ffedede2` |
| `tspe-limites-fonctions`         | T_SPE  | Décrire le comportement aux bords : les limites de fonctions                                       | fait (#4599, 2026-12-25)                               | `22094f3a`, `398bd95c` |
| `tspe-continuite`                | T_SPE  | Parcourir sans rupture : la continuité                                                             | fait (#4597, 2026-12-25)                               | `1a329c9c`, `49f8c058` |
| `tspe-convexite`                 | T_SPE  | Décrire la courbure d'une courbe : la convexité                                                    | fait (#4595, 2026-12-25)                               | `0f823110`, `aa956e2b` |
| `tspe-logarithme`                | T_SPE  | Ramener l'immense à l'échelle humaine : la fonction logarithme                                     | classiques-tspe-logarithme (2026-12-25)                |                        |
| `tspe-sinus-cosinus`             | T_SPE  | Modéliser un phénomène périodique : sinus et cosinus                                               | classiques-tspe-sinus-cosinus (2026-12-25)             |                        |
| `tspe-equations-differentielles` | T_SPE  | Trouver une fonction à partir de sa vitesse de variation : les équations différentielles           | classiques-tspe-equations-differentielles (2026-12-25) |                        |
| `tspe-integration`               | T_SPE  | Mesurer une aire, mesurer une variation : le calcul intégral                                       |                                                        |                        |
| `tspe-denombrement`              | T_SPE  | Compter sans tout énumérer : le dénombrement                                                       |                                                        |                        |
| `tspe-loi-binomiale`             | T_SPE  | Prévoir le nombre de succès sur plusieurs essais : la loi binomiale                                |                                                        |                        |
| `tspe-grands-nombres`            | T_SPE  | Dompter le hasard à grande échelle : la loi des grands nombres                                     |                                                        |                        |
| `tspe-espace-vecteurs`           | T_SPE  | Se repérer et se déplacer dans l'espace : les vecteurs                                             |                                                        |                        |
| `tspe-espace-produit-scalaire`   | T_SPE  | Mesurer l'espace : le produit scalaire                                                             |                                                        |                        |
| `tspe-espace-equations`          | T_SPE  | De la figure aux calculs : représenter les objets de l'espace par des équations                    |                                                        |                        |
| `2de-nombres-reels`              | 2      | Situer et encadrer un nombre : les nombres réels                                                   |                                                        |                        |
| `2de-multiples-diviseurs`        | 2      | Raisonner sur les entiers : multiples et diviseurs                                                 |                                                        |                        |
| `2de-calcul-algebrique`          | 2      | Choisir la bonne écriture : le calcul algébrique                                                   |                                                        |                        |
| `2de-equations`                  | 2      | Trouver toutes les solutions : équations et inéquations                                            |                                                        |                        |
| `2de-notion-fonction`            | 2      | Décrire une dépendance : la notion de fonction                                                     |                                                        |                        |
| `2de-variations`                 | 2      | Repérer un maximum : variations et extrémums                                                       |                                                        |                        |
| `2de-fonctions-reference`        | 2      | Se faire un répertoire de courbes : les fonctions de référence                                     |                                                        |                        |
| `2de-tableaux-signes`            | 2      | Résoudre en étudiant le signe : les tableaux de signes                                             |                                                        |                        |
| `2de-vecteurs`                   | 2      | Décrire un déplacement : les vecteurs                                                              |                                                        |                        |
| `2de-droites`                    | 2      | Décrire une droite par un calcul : les équations de droites                                        |                                                        |                        |
| `2de-information-chiffree`       | 2      | Mesurer une hausse ou une baisse : l'information chiffrée                                          |                                                        |                        |
| `2de-statistiques`               | 2      | Comparer deux séries : moyenne, médiane, dispersion                                                |                                                        |                        |
| `2de-tableaux-croises`           | 2      | Croiser deux caractères : les tableaux croisés                                                     |                                                        |                        |
| `2de-probabilites`               | 2      | Ne pas se laisser piéger par un test : les probabilités conditionnelles                            |                                                        |                        |
| `tcomp-suites`                   | T_COMP | Suivre une évolution jusqu'à l'équilibre : les suites                                              |                                                        |                        |
| `tcomp-continuite`               | T_COMP | Résoudre f(x) = k sans formule : continuité et variations                                          |                                                        |                        |
| `tcomp-convexite`                | T_COMP | Décrire la courbure d'une courbe : la convexité                                                    |                                                        |                        |
| `tcomp-logarithme`               | T_COMP | Résoudre quand l'inconnue est en exposant : le logarithme                                          |                                                        |                        |
| `tcomp-primitives`               | T_COMP | Trouver une fonction à partir de sa vitesse de variation : primitives et équations différentielles |                                                        |                        |
| `tcomp-integration`              | T_COMP | Calculer une aire, une moyenne : l'intégration                                                     |                                                        |                        |
| `tcomp-loi-binomiale`            | T_COMP | Prévoir le nombre de succès sur plusieurs essais : la loi binomiale                                |                                                        |                        |
| `tcomp-loi-geometrique`          | T_COMP | Prévoir l'attente du premier succès : la loi géométrique                                           |                                                        |                        |
| `tcomp-lois-densite`             | T_COMP | Modéliser une durée aléatoire : les lois à densité                                                 |                                                        |                        |
| `tcomp-ajustement`               | T_COMP | Chercher une loi dans un nuage de points : l'ajustement                                            |                                                        |                        |
| `1gen-lineaire`                  | 1_GEN  | Ajouter la même quantité : la variation linéaire                                                   |                                                        |                        |
| `1gen-suites-geometriques`       | 1_GEN  | Évoluer au même taux : les suites géométriques                                                     |                                                        |                        |
| `1gen-exponentielles`            | 1_GEN  | Évoluer en continu au même taux : les fonctions exponentielles                                     |                                                        |                        |
| `1gen-second-degre`              | 1_GEN  | Trouver un sommet : les fonctions du second degré                                                  |                                                        |                        |
| `1gen-ajustement`                | 1_GEN  | Prévoir à partir de données : l'ajustement affine                                                  |                                                        |                        |
| `1gen-independance`              | 1_GEN  | Répéter une expérience : l'indépendance                                                            |                                                        |                        |
