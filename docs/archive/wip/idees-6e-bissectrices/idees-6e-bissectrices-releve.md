# Relevé « Bissectrices » de 6e (2026-11-29)

Chantier [`idees-6e-bissectrices`](idees-6e-bissectrices-progress.md). J'ai lu le code des 3 exercices 6G5 de
l'autre plateforme dans la copie locale, et je les ai comparés à nos modèles de prod (MCP, lecture seule).
Points de 6e : 6-171 (connaître la définition de la bissectrice d'un angle saillant) et 6-172 (l'utiliser
pour des constructions et des problèmes). Les bornes ne disent rien de plus (« — (général) »). BO :
`src/lib/server/programmes/transcriptions/cycle-3/6-espace.md`, « Bissectrice d'un angle saillant ».

## Nos modèles (prod, 2026-11-29)

Aucun autre modèle, à aucun niveau, ne parle de bissectrice (recherche dans les titres et les variations).

| Point | Modèle                                           | Variations                                                                                                                                                                  |
| ----- | ------------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 6-171 | e60b68f8 Définition de la bissectrice d'un angle | 3 : v1 cette demi-droite est-elle la bissectrice (figure, choix) ; v2 la définition (choix) ; v3 [Oz) bissectrice, $\widehat{AOz} = c$ (20 à 80), mesure de $\widehat{AOB}$ |
| 6-172 | 03bf0d26 Construire la bissectrice d'un angle    | 1 : figure à compléter, `verifier: droite d = bissectrice(A, O, B)`, **trois angles écrits en dur** (environ 59°, 101° et 50°)                                              |

Les deux sont sous la sous-notion « médiatrice et bissectrice ». Aucun n'est réservé par une autre session.

## Les exercices

| Id     | Ce qu'on demande (plages lues dans le code)                                                                                                                                                                                                                                                 | Forme chez eux                         | Nos modèles | Verdict                                                                                                       | Fiche |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------- | ----------- | ------------------------------------------------------------------------------------------------------------- | ----- |
| 6G5A   | [BI) bissectrice de $\widehat{ABC}$. Direct : $\widehat{ABC}$ donné (double d'un angle de 20 à 89°, multiples de 10, pairs ou quelconques), trouver $\widehat{ABI}$. Indirect : $\widehat{ABI}$ donné, trouver $\widehat{ABC}$. Figure en option (l'angle donné et sa mesure). Unité exigée | saisie avec « ° »                      | e60b68f8 v3 | 🟡 l'indirect existe (v3) ; le direct (prendre la moitié) manque, et la moitié d'un impair (36,5°) jamais vue | F1    |
| 6G5A-1 | Tableau de 5 colonnes, lignes $\widehat{ABC}$ et $\widehat{ABI}$ : dans chaque colonne une des deux mesures est donnée, l'autre à trouver. Niveaux : moitiés entières, moitiés d'entiers quelconques (1 à 189), angles décimaux au dixième (10,0 à 160,9 ; moitié au centième)              | tableau à compléter                    | aucun       | ❌ le mélange des deux sens dans un même exercice, et les décimaux, absents                                   | F2    |
| 6G5B   | Construire la bissectrice d'un angle tracé, mesure affichée : aigu (20 à 90°), obtus (91 à 134°), très ouvert (135 à 160°). Correction : la construction au compas et la mesure de la moitié                                                                                                | papier seulement (pas de vérification) | 03bf0d26 v1 | 🟡 notre construction est jugée, mais sur trois angles fixes, jamais très ouverts                             | F3    |

## Ce que leur format fait et pas le nôtre

Rien : le tableau à compléter (case `$?$` dans un tableau markdown) et la figure à compléter jugée (contrôle
`bissectrice`) couvrent les trois exercices. Leur construction n'est pas vérifiée ; la nôtre l'est.

## Remarques

- 6-172 parle aussi de « résoudre des problèmes » avec la bissectrice. Leur rubrique n'en a aucun (au-delà
  du calcul de 6G5A) ; je n'en invente pas.
- Leur 6G5A-1 tire des angles jusqu'à 189° au niveau 2 : au-delà de 180°, l'angle n'est plus saillant, hors
  du BO (« angle saillant »). Chez nous, les angles restent sous 180°.
