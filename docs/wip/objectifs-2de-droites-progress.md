---
title: Objectifs de « Décrire une droite par un calcul : les équations de droites » (2de)
date: 2026-12-30
status: en cours (étape 2, paquets)
---

# Objectifs du chapitre « Décrire une droite par un calcul : les équations de droites » (2de)

## Reprendre ici

- **État** : étape 1 finie, liste de 28 objectifs validée par David le 2026-12-30. Étape 2 en cours.
- **Prochaine action** : étape 2 : les deux paquets, groupe par groupe.
- **En attente de David** : la validation des paquets, groupe par groupe.
- **Pièges** : le chapitre `2de-vecteurs` (autre session) a déjà « Dire si trois points sont alignés », « Dire si deux droites
  sont parallèles » (par les vecteurs) et « Trouver une coordonnée pour que… » : ne pas toucher ses modèles.
- **Worktree** : `../ubumaths-wt-objectifs-2de-droites`, branche `feat/objectifs-2de-droites`.

Démarche : skill `/objectifs-chapitre`.

## Relevé en prod (2026-12-30)

- Un seul modèle de chapitre sur ce sujet : `468e3166-e709-4c7e-b4bb-65d96d25670f`, en brouillon, aucune classe liée,
  22 séries, aucun document, aucun objectif. « Lire une droite : les fonctions affines » (`112d8ebb`) est de 3e.
- 21 points du programme : 17 attendus, 4 approfondissements (2-321 à 2-324).

## Étape 1 : la liste (validée par David le 2026-12-30, telle quelle)

**Vecteur directeur et pente**

1. Reconnaître les vecteurs directeurs d'une droite
2. Lire un vecteur directeur d'une droite sur un graphique
3. Calculer la pente d'une droite passant par deux points
4. Lire la pente d'une droite sur un graphique
5. Passer d'un vecteur directeur à la pente, et inversement

**Utiliser une équation de droite**

6. Dire si un point est sur une droite dont on connaît une équation
7. Trouver la coordonnée manquante d'un point d'une droite
8. Trouver la pente d'une droite avec son équation
9. Trouver un vecteur directeur d'une droite avec son équation
10. Passer d'une équation cartésienne à l'équation réduite, et inversement

**Droites et graphiques**

11. Tracer une droite avec son équation réduite
12. Tracer une droite avec une équation cartésienne
13. Tracer une droite avec un point et sa pente, ou un point et un vecteur directeur
14. Lire l'équation réduite d'une droite sur un graphique

**Trouver une équation de droite**

15. Trouver une équation d'une droite passant par deux points
16. Trouver une équation d'une droite avec un point et sa pente
17. Trouver une équation d'une droite avec un point et un vecteur directeur
18. Trouver une équation de la parallèle à une droite passant par un point
19. Trouver l'équation d'une droite parallèle à un axe

**Points alignés, droites parallèles ou sécantes**

20. Dire si trois points sont alignés
21. Dire si deux droites sont parallèles ou sécantes avec leurs équations
22. Calculer les coordonnées du point d'intersection de deux droites
23. Lire les coordonnées du point d'intersection de deux droites sur un graphique
24. Trouver un nombre pour que des points soient alignés ou des droites parallèles

**Résoudre un problème avec des droites**

25. Représenter une situation par une droite et s'en servir
26. Résoudre un problème où deux droites se croisent
27. Résoudre un problème de géométrie avec des équations de droites
28. Choisir la méthode adaptée pour un problème de droites

### Points du programme

| Objectifs    | Points (2-) |
| ------------ | ----------- |
| 1            | 311         |
| 2            | 444         |
| 3, 5         | 313         |
| 4            | 315         |
| 6, 7, 10, 19 | 312, 439    |
| 8            | 442         |
| 9            | 443         |
| 11           | 316         |
| 12           | 445         |
| 14, 15       | 314         |
| 16, 18       | 441         |
| 17           | 440         |
| 20, 24       | 317         |
| 21, 24       | 318         |
| 22, 23, 26   | 319         |

- Point attendu sans objectif : 320, une démonstration ; elle reste dans la série « Démonstrations ».
- Les 4 approfondissements n'ont pas d'objectif, dont les deux algorithmes en Python (321, 322) : leurs séries restent.
- Au-delà des mots du programme : 5, 13, 18, 25, 27, 28.
- Le n° 20 est aussi au chapitre des vecteurs (son n° 23) : 2-317 est relié aux deux idées, et l'élève choisit sa méthode.
  Ici, les modèles partent d'une équation de droite ou des pentes.
- Le n° 27 n'a aucun modèle existant : tout serait à créer.

## Étape 2 : les deux paquets

Un modèle à créer est dans les deux paquets, sauf mention contraire : « Me tester » cache le coup de pouce.

**Vecteur directeur et pente : PROPOSÉ le 2026-12-30, pas encore validé.** 11 modèles à créer.

1. Reconnaître les vecteurs directeurs d'une droite
   - M'entraîner : `7d605742`, O1a, O1b.
   - Me tester, à créer, même énoncé, « coche les vecteurs directeurs de (AB) » : O1a, droite oblique (pièges :
     coordonnées de B, coordonnées échangées, un signe changé) ; O1b, droite parallèle à un axe.
2. Lire un vecteur directeur sur un graphique
   - M'entraîner : `2540ca82`, O2a, O2b.
   - Me tester, à créer, même énoncé : O2a, droite oblique, aucun point marqué ; O2b, droite horizontale ou verticale.
     Tout vecteur directeur juste est accepté.
3. Calculer la pente avec deux points
   - M'entraîner : `7d6cf480`, O3a, O3b.
   - Me tester, à créer : O3a, pente entière ou fraction, coordonnées négatives ; O3b, choix : pente nulle, pas de
     pente, ou pente non nulle (droite horizontale, verticale, ou presque).
4. Lire la pente sur un graphique
   - M'entraîner : `f381c646`, `0d0e88f5` et `b9771108` (3e, « coefficient directeur »), O4a, O4b, O4c.
   - Me tester, à créer, même énoncé : O4a, pente entière ; O4b, fraction ; O4c, axes gradués autrement que de 1 en 1
     (piège : compter les carreaux).
5. Passer d'un vecteur directeur à la pente, et inversement
   - M'entraîner et me tester, à créer (aucun modèle existant) : O5a, du vecteur à la pente ; O5b, de la pente à un
     vecteur directeur, fractions comprises.

Pas pris : `4542a3e5` (méthode, reste dans sa série) ; `09f0c9ec` (30 images fixes) ; `272665a9` (signes de m et p) ;
`ddb2bf4e` (taux d'accroissement, chapitre des fonctions).
