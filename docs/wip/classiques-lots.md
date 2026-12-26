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

| Lot                              | Niveau | Chapitre                                                                                           | Pris par                                         | Notes                  |
| -------------------------------- | ------ | -------------------------------------------------------------------------------------------------- | ------------------------------------------------ | ---------------------- |
| `1spe-suites`                    | 1_SPE  | Modéliser un phénomène discret : les suites                                                        | fait (#4548, 2026-12-24)                         | pilote                 |
| `1spe-second-degre`              | 1_SPE  | Sortir du modèle linéaire : le second degré                                                        | fait (#4570, 2026-12-25)                         | `9e622aeb`, `30fbafc7` |
| `1spe-derivation`                | 1_SPE  | Mesurer une vitesse de variation : la dérivation                                                   | fait (#4572, 2026-12-25)                         | `2f48f273`, `b84af817` |
| `1spe-exponentielle`             | 1_SPE  | Modéliser un phénomène explosif : la fonction exponentielle                                        | fait (#4571, 2026-12-25)                         | `61326d4f`, `94f717ef` |
| `1spe-trigonometrie`             | 1_SPE  | Prolonger la notion d'angle : la trigonométrie                                                     | fait (#4579, 2026-12-25)                         | `0e6c5db7`, `354947db` |
| `1spe-produit-scalaire`          | 1_SPE  | Calculer angles et longueurs dans tout triangle : le produit scalaire                              | fait (#4581, 2026-12-25)                         | `3bcbdb27`, `133e7a08` |
| `1spe-geometrie-reperee`         | 1_SPE  | Calculer pour démontrer : la géométrie repérée                                                     | fait (#4583, 2026-12-25)                         | `27d7397c`, `d2b8aaa4` |
| `1spe-probabilites`              | 1_SPE  | Quantifier le hasard : les probabilités                                                            | fait (#4587, 2026-12-25)                         | `5e79aafd`, `c41ccbd2` |
| `tspe-recurrence-limites`        | T_SPE  | Prouver pas à pas, prédire à l'infini : récurrence et limites de suites                            | fait (#4588, 2026-12-25)                         | `0a8d5d40`, `ffedede2` |
| `tspe-limites-fonctions`         | T_SPE  | Décrire le comportement aux bords : les limites de fonctions                                       | fait (#4599, 2026-12-25)                         | `22094f3a`, `398bd95c` |
| `tspe-continuite`                | T_SPE  | Parcourir sans rupture : la continuité                                                             | fait (#4597, 2026-12-25)                         | `1a329c9c`, `49f8c058` |
| `tspe-convexite`                 | T_SPE  | Décrire la courbure d'une courbe : la convexité                                                    | fait (#4595, 2026-12-25)                         | `0f823110`, `aa956e2b` |
| `tspe-logarithme`                | T_SPE  | Ramener l'immense à l'échelle humaine : la fonction logarithme                                     | fait (#4605, 2026-12-25)                         | `ddc38f71`, `1939c164` |
| `tspe-sinus-cosinus`             | T_SPE  | Modéliser un phénomène périodique : sinus et cosinus                                               | fait (#4608, 2026-12-25)                         | `e033ba30`, `6ff66f28` |
| `tspe-equations-differentielles` | T_SPE  | Trouver une fonction à partir de sa vitesse de variation : les équations différentielles           | fait (#4604, 2026-12-25)                         | `aadd874d`, `ddea2343` |
| `tspe-integration`               | T_SPE  | Mesurer une aire, mesurer une variation : le calcul intégral                                       | fait (#4612, 2026-12-25)                         | `460fb71a`, `104f8f49` |
| `tspe-denombrement`              | T_SPE  | Compter sans tout énumérer : le dénombrement                                                       | fait (#4615, 2026-12-25)                         | `6c4c78f8`, `d7834385` |
| `tspe-loi-binomiale`             | T_SPE  | Prévoir le nombre de succès sur plusieurs essais : la loi binomiale                                | fait (#4613, 2026-12-25)                         | `9af03ff5`, `d33aee46` |
| `tspe-grands-nombres`            | T_SPE  | Dompter le hasard à grande échelle : la loi des grands nombres                                     | fait (#4618, 2026-12-25)                         | `defe173b`, `53a81cb0` |
| `tspe-espace-vecteurs`           | T_SPE  | Se repérer et se déplacer dans l'espace : les vecteurs                                             | fait (#4619, 2026-12-25)                         | `44f19c39`, `47cf82bd` |
| `tspe-espace-produit-scalaire`   | T_SPE  | Mesurer l'espace : le produit scalaire                                                             | fait (#4620, 2026-12-25)                         | `be3bc82b`, `431a7e5a` |
| `tspe-espace-equations`          | T_SPE  | De la figure aux calculs : représenter les objets de l'espace par des équations                    | fait (#4626, 2026-12-25)                         | `10f4fbdf`, `af07948d` |
| `2de-nombres-reels`              | 2      | Situer et encadrer un nombre : les nombres réels                                                   | fait (#4623, 2026-12-25)                         | `11f9a6bc`, `c2167fb5` |
| `2de-multiples-diviseurs`        | 2      | Raisonner sur les entiers : multiples et diviseurs                                                 | fait (#4625, 2026-12-25)                         | `51939327`, `a20326b1` |
| `2de-calcul-algebrique`          | 2      | Choisir la bonne écriture : le calcul algébrique                                                   | fait (#4632, 2026-12-25)                         | `08acbfdb`             |
| `2de-equations`                  | 2      | Trouver toutes les solutions : équations et inéquations                                            | fait (#4630, 2026-12-25)                         | `0336a62d`, `065780ff` |
| `2de-notion-fonction`            | 2      | Décrire une dépendance : la notion de fonction                                                     | fait (#4631, 2026-12-25)                         | `98c76de5`, `b0704024` |
| `2de-variations`                 | 2      | Repérer un maximum : variations et extrémums                                                       | fait (#4634, 2026-12-25)                         | `51391aea`, `1a21dedc` |
| `2de-fonctions-reference`        | 2      | Se faire un répertoire de courbes : les fonctions de référence                                     | fait (#4636, 2026-12-25)                         | `e4add039`             |
| `2de-tableaux-signes`            | 2      | Résoudre en étudiant le signe : les tableaux de signes                                             | fait (#4633, 2026-12-25)                         | `fd0864dc`, `e5cd1e8e` |
| `2de-vecteurs`                   | 2      | Décrire un déplacement : les vecteurs                                                              | fait (#4639, 2026-12-25)                         | `b44fa1f5`, `2950e478` |
| `2de-droites`                    | 2      | Décrire une droite par un calcul : les équations de droites                                        | fait (#4638, 2026-12-25)                         | `4cc3ec27`, `5aa0b5b9` |
| `2de-information-chiffree`       | 2      | Mesurer une hausse ou une baisse : l'information chiffrée                                          | fait (#4637, 2026-12-25)                         | `9d2c74cf`             |
| `2de-statistiques`               | 2      | Comparer deux séries : moyenne, médiane, dispersion                                                | fait (#4644, 2026-12-25)                         | `4a203330`             |
| `2de-tableaux-croises`           | 2      | Croiser deux caractères : les tableaux croisés                                                     | fait (#4643, 2026-12-25)                         | `f090d27c`, `6d1cd044` |
| `2de-probabilites`               | 2      | Ne pas se laisser piéger par un test : les probabilités conditionnelles                            | fait (#4642, 2026-12-25)                         | `4100e6f4`, `e8e251cb` |
| `tcomp-suites`                   | T_COMP | Suivre une évolution jusqu'à l'équilibre : les suites                                              | fait (#4646, 2026-12-26)                         | `1c18297d`, `80671619` |
| `tcomp-continuite`               | T_COMP | Résoudre f(x) = k sans formule : continuité et variations                                          | fait (#4645, 2026-12-26)                         | `5c401528`, `9c7fcec4` |
| `tcomp-convexite`                | T_COMP | Décrire la courbure d'une courbe : la convexité                                                    | fait (#4647, 2026-12-26)                         | `c9ad664b`             |
| `tcomp-logarithme`               | T_COMP | Résoudre quand l'inconnue est en exposant : le logarithme                                          | fait (#4651, 2026-12-26)                         | `27baf844`             |
| `tcomp-primitives`               | T_COMP | Trouver une fonction à partir de sa vitesse de variation : primitives et équations différentielles | fait (#4650, 2026-12-26)                         | `1534a4bb`             |
| `tcomp-integration`              | T_COMP | Calculer une aire, une moyenne : l'intégration                                                     | fait (#4658, 2026-12-26)                         | `ec924fc4`, `5de82dd4` |
| `tcomp-loi-binomiale`            | T_COMP | Prévoir le nombre de succès sur plusieurs essais : la loi binomiale                                | fait (#4656, 2026-12-26)                         | `260a71fc`, `ecd174bb` |
| `tcomp-loi-geometrique`          | T_COMP | Prévoir l'attente du premier succès : la loi géométrique                                           | fait (#4654, 2026-12-26)                         | `7261131a`, `b8fca7b4` |
| `tcomp-lois-densite`             | T_COMP | Modéliser une durée aléatoire : les lois à densité                                                 | fait (#4662, 2026-12-26)                         | `384b4345`, `9b18130e` |
| `tcomp-ajustement`               | T_COMP | Chercher une loi dans un nuage de points : l'ajustement                                            | fait (#4665, 2026-12-26)                         | `10a887e4`             |
| `1gen-lineaire`                  | 1_GEN  | Ajouter la même quantité : la variation linéaire                                                   | fait (#4661, 2026-12-26)                         | `f5bff102`             |
| `1gen-suites-geometriques`       | 1_GEN  | Évoluer au même taux : les suites géométriques                                                     | classiques-1gen-suites-geometriques (2026-12-26) |                        |
| `1gen-exponentielles`            | 1_GEN  | Évoluer en continu au même taux : les fonctions exponentielles                                     | classiques-1gen-exponentielles (2026-12-26)      |                        |
| `1gen-second-degre`              | 1_GEN  | Trouver un sommet : les fonctions du second degré                                                  | classiques-1gen-second-degre (2026-12-26)        |                        |
| `1gen-ajustement`                | 1_GEN  | Prévoir à partir de données : l'ajustement affine                                                  |                                                  |                        |
| `1gen-independance`              | 1_GEN  | Répéter une expérience : l'indépendance                                                            |                                                  |                        |
