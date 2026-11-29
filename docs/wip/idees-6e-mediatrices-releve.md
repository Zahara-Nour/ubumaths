# Relevé « Médiatrices » de 6e (2026-11-29)

Chantier [`idees-6e-mediatrices`](idees-6e-mediatrices-progress.md). Lecture des 5 exercices 6G3 de l'autre
plateforme (copie locale, code lu, `-old` ignoré ; 6G3B-2 et 6G3C-1 héritent de classes de 5e et de 6G2C-1, lues
aussi), comparés à nos modèles de prod (MCP, lecture seule). Points de 6e : 6-165 (définition), 6-166 (propriété
caractéristique), 6-167 (problèmes). BO : `src/lib/server/programmes/transcriptions/cycle-3/6-espace.md`
(« Médiatrice d'un segment ») ; bornes : `docs/systeme/programmes/bornes/cycle3.md` (aucune précision pour ces
trois points).

## Nos modèles (prod, 2026-11-29)

| Point | Modèle                                                     | Variations                                                                                                                                                           |
| ----- | ---------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 6-165 | 15f9d78b Définition de la médiatrice d'un segment          | 2 : la droite $d$ est-elle la médiatrice (figure, oui / non : pas perpendiculaire / pas par le milieu) ; qu'est-ce que la médiatrice (choix)                         |
| 6-165 | c52b5ea3 Tracer la médiatrice d'un segment sur quadrillage | 3 : [AB] horizontal, vertical, oblique ; droite + équerre                                                                                                            |
| 6-166 | ed444b1d Construire la médiatrice d'un segment             | 1 : compas et règle, papier uni                                                                                                                                      |
| 6-166 | 9e90342c Propriété caractéristique de la médiatrice        | 3 : M sur $d$, MA donné → MB (figure) ; MA, MB donnés → M sur la médiatrice ? (oui / plus près de A / de B, sans figure) ; tableau de 4 points, lesquels sont dessus |
| 6-167 | eadf2049 Calculer avec la médiatrice                       | 3 : périmètre de MAB ; MA d'après le périmètre ; périmètre de AMBN                                                                                                   |
| 6-167 | 1b2ed3a5 Problèmes avec la médiatrice                      | 3 : pourquoi le centre est sur la médiatrice d'une corde ; où est le centre d'un cercle passant par A et B ; le puits au bord de la route                            |
| 6-177 | c199bf10 Les médiatrices d'un triangle sont concourantes   | 2 : la 3e médiatrice passe-t-elle par O ; vrai / faux                                                                                                                |
| 6-178 | 0ecb0f0e, ec11ca90                                         | cercle circonscrit : construire, connaître                                                                                                                           |

Aucun modèle ne fait construire la médiatrice **à la règle graduée et à l'équerre sur papier uni** (outil n° 38,
livré le 2026-11-28, #3299), ni **justifier** une réponse (« oui, car … »), ni compléter la propriété dans un sens
puis dans l'autre, ni **lire un demi-plan grisé** en condition sur des distances.

## Les exercices

| Id     | Ce qu'on demande (plages lues dans le code)                                                                                                                                                                                                                                          | Forme chez eux                             | Nos modèles                         | Verdict                                                                                                   | Fiche  |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------ | ----------------------------------- | --------------------------------------------------------------------------------------------------------- | ------ |
| 6G3B   | Construire 1 à 3 médiatrices de segments pris parmi 2 à 5 points ; au choix « avec une perpendiculaire » (milieu puis perpendiculaire) ou « avec des cercles » ; vérification de la droite et de la couleur                                                                          | figure interactive                         | ed444b1d (compas), c52b5ea3 (quad.) | 🟡 la méthode « milieu + équerre » sur papier uni absente ; plusieurs médiatrices à la fois : outil       | F1, O1 |
| 6G3B-1 | Deux segments [AB] et [CD] ; construire leurs médiatrices, les prolonger, lire dans quelle case d'une grille 6 × 6 (A1..F6) tombe leur point d'intersection (cible auto-corrective)                                                                                                  | papier, case de la grille                  | c199bf10, 0ecb0f0e (triangle)       | ❌ deux médiatrices + point d'intersection dans une même figure : `droite m = …` ne se mêle à rien        | O1     |
| 6G3B-2 | Compléter trois phrases : « La médiatrice d'un segment est … », « Si un point est sur la médiatrice d'un segment, alors … », « Si un point est à égale distance des extrémités d'un segment, alors … » ; 7 propositions (hauteur, 180°, inégalité triangulaire en leurres)           | liste déroulante                           | 15f9d78b v2 (la définition seule)   | 🟡 les deux sens de la propriété absents                                                                  | F2     |
| 6G3C   | A, B (AB de 3 à 6 cm), C sur la médiatrice ou décalé de 0,1 à 0,5 cm. « C appartient-il à la médiatrice ? Justifier » (CA, CB affichés sur la figure, au mm) ; « C est-il équidistant de A et B ? Justifier » (médiatrice tracée et codée). Corrigé : la propriété, dans le bon sens | réponse rédigée, non interactive           | 9e90342c v1, v2 (sans figure)       | 🟡 la justification (quelle propriété, dans quel sens) jamais demandée ; les longueurs lues sur la figure | F2     |
| 6G3C-1 | Une figure : la médiatrice de [AB] en rouge (M sur la droite rouge → $MA = MB$) ou le demi-plan grisé du côté de A ou de B (→ $MA < MB$) ; l'élève remplit le signe                                                                                                                  | signes <, =, > à remplir (clavier compare) | 9e90342c v2 (le sens inverse)       | ❌ lire une région (droite ou demi-plan) en condition absent                                              | F3     |

## Ce que leur format fait et pas le nôtre

- **Plusieurs droites à construire et leur point d'intersection** dans une même figure à compléter (6G3B à 2 ou 3
  médiatrices, 6G3B-1) : `droite m = <expression>` ne se mêle à aucune autre vérification, et n'entre pas dans une
  figure composée. Outil proposé O1 (voisin du n° 98, « le triangle puis son cercle circonscrit »).
- Leur cible auto-corrective (case d'une grille) sert au papier ; chez nous, la figure à compléter juge le tracé
  lui-même : on ne la reprend pas.
- Le reste se fait chez nous : `outils: droite, regle, point, equerre` + `droite m = mediatrice(A, B)` (n° 38) ;
  bloc `figure` avec un polygone rempli pour griser un demi-plan ; case choix pour une justification.
