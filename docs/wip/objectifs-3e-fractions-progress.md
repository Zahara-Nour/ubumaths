---
title: Objectifs de « Simplifier pour mieux calculer : les fractions » (3e)
date: 2026-12-31
status: en cours
---

# Objectifs du chapitre « Simplifier pour mieux calculer : les fractions » (3e)

## Reprendre ici

_Mis à jour le 2026-12-31._

- **État** : lot réservé, relevé en prod fait, liste de 21 objectifs proposée.
- **Prochaine action** : après la validation de la liste, les paquets du groupe « Nombres premiers » (étape 2).
- **En attente de David** : valider la liste des objectifs (étape 1).
- **Pièges** : les calculs (n° 11 à 15) sont un automatisme du BO de 3e sans point de 3e ; leurs modèles sont classés
  en 4e et en 5e, à dire au moment des paquets. Modèles partagés : ne pas les découper sur place.
- **Worktree** : `../ubumaths-wt-objectifs-3e-fractions`, branche `feat/objectifs-3e-fractions`.

Démarche : skill `/objectifs-chapitre`. Pilote : [second degré de 1re spé](objectifs-chapitre-progress.md).

## Relevé en prod (2026-12-31)

- Un seul modèle de chapitre de 3e sur le sujet : `87b2f192-2acb-4780-93b8-39d086e98fbe`, en brouillon, aucune classe
  liée. Les chapitres de fractions de 4e, 5e et 6e sont d'autres années.
- 14 séries au fichier `scripts/series/chapitres/3-fractions.json` : 12 du bloc, 2 de Préparation.
- 3 points reliés, tous « attendu » : 3-001 (fraction irréductible), 3-003 (problèmes avec des fractions),
  3-010 (décomposer un entier en facteurs premiers).
- Automatismes du BO de 3e sans point relié : les quatre opérations sur les fractions, le dénominateur commun (pour
  additionner, soustraire, comparer), les critères de divisibilité par 2, 3, 5 et 9.

## Étape 1 : la liste (proposée le 2026-12-31, à valider)

**Nombres premiers**

1. Utiliser les critères de divisibilité par 2, 3, 5 et 9
2. Dire si un nombre entier est premier
3. Décomposer un nombre entier en produit de facteurs premiers
4. Trouver le plus grand nombre de lots identiques
5. Trouver quand deux évènements réguliers se reproduisent ensemble

**Simplifier et comparer**

6. Dire si une fraction est irréductible
7. Rendre une fraction irréductible
8. Rendre irréductible une fraction avec de grands nombres
9. Mettre deux fractions au même dénominateur
10. Comparer deux fractions

**Calculer avec des fractions**

11. Additionner et soustraire des fractions
12. Multiplier des fractions
13. Donner l'inverse d'un nombre
14. Diviser des fractions
15. Calculer une expression avec plusieurs opérations sur des fractions

**Problèmes avec des fractions**

16. Choisir le calcul qui résout un problème de fractions
17. Calculer une fraction d'une quantité ou d'une autre fraction
18. Trouver la fraction qui reste
19. Résoudre un problème avec une fraction du reste
20. Retrouver une quantité quand on en connaît une fraction
21. Trouver combien de parts on peut faire dans une quantité

Couverture des points : 3-010 → 3 ; 3-001 → 6, 7, 8 ; 3-003 → 16 à 21. Automatismes : 1, 9 à 12 et 14 ; 13 et 15
reprennent la 4e. Sans point de 3e : 2, 4 et 5 (« Partages et rencontres », série gardée par David le 2026-12-12).
