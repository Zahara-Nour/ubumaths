# Objectifs des chapitres

## Reprendre ici

- **État** : conception avec David, rien de codé, rien en prod. Aucun des 111 modèles de chapitre
  (6e à Terminale) n'a d'objectif (relevé en prod du 2026-12-27).
- **Prochaine action** : étape 2, les deux paquets de chaque objectif, groupe par groupe. « Formes »
  (n° 1 à 4) validé ; le suivant : « Racines et factorisation » (n° 5 à 11).
- **En attente de David** : rien.
- **Pièges** : un objectif est aujourd'hui un texte coché par l'élève (`chapter_checklist_items`),
  sans lien avec les modèles de questions.
- **Worktree** : aucun.

## Tranché par David (2026-12-27)

- Pas de nombre limité d'objectifs ; ne pas calquer les points du programme.
- Énoncé clair pour un élève ; un savoir-faire, jamais une question de cours.
- Un objectif se relie à des modèles de questions qui le font travailler et le valident.
- Modifier, retirer ou ajouter des modèles est permis : c'est le moment, peu d'élèves utilisent le site.
- **Un objectif ne promet que ce que la réponse de l'élève peut montrer** : le résultat, par n'importe
  quelle méthode. Le choix de la méthode est un objectif séparé. Donc jamais « sans le discriminant ».
- **Chaque objectif a deux paquets de modèles de questions** : « m'entraîner » (avec aide) et « me tester »
  (sans aide). Un modèle peut être dans les deux. Pas de « sur-modèle » : l'objectif rassemble des
  modèles ordinaires.
- **« Me tester » : un modèle par type de question**, tous à réussir pour valider l'objectif. Les types
  suivent les erreurs possibles, pas les méthodes (factoriser : a = 1, a ≠ 1, racine double, pas de
  racine). Beaucoup d'objectifs n'en ont qu'un.
- **Validation : la règle des séries, telle quelle** (`series-mastery.ts`, ADR 0060) : chaque modèle de
  « me tester » juste sur les deux derniers jours où l'élève y a répondu, la dernière réponse du jour
  comptant seule. Un objectif validé peut se perdre. Aucun indice dans « me tester ».
- **Case cochée par l'élève** : retirée quand l'objectif a des questions, remplacée par un état calculé
  (gris, orange avec « 2 / 4 », vert, comme les séries). Gardée pour un objectif sans question, avec la
  mention « à cocher toi-même ».
- **Un approfondissement du programme n'est jamais un objectif** (`exigence = approfondissement`) : les
  séries « Pour aller plus loin » restent, sans compter.

## Ordre du chantier (validé le 2026-12-27)

Pilote : le second degré de 1re spé en entier, avant les 110 autres chapitres.

1. La liste des objectifs, validée par David.
2. Pour chaque objectif, ses deux paquets : modèles à découper, à créer, à retirer.
3. Le site : lien objectif ↔ modèles, état calculé, boutons « M'entraîner » et « Me tester ».
4. Essai par quelques élèves (le modèle de chapitre est en brouillon : il faudra le rendre visible à une classe).
5. Étape ajoutée à `/series-chapitre`, puis les autres chapitres.

## Second degré (1re spé) : les 31 objectifs (validés par David le 2026-12-27)

**Formes**

1. Reconnaître une fonction du second degré et dire sous quelle forme elle est écrite
2. Développer une forme factorisée ou canonique
3. Mettre une expression du second degré sous forme canonique
4. Choisir la forme la plus pratique pour répondre à une question

**Racines et factorisation**

5. Vérifier qu'un nombre est une racine
6. Donner les racines d'une expression factorisée
7. Trouver l'autre racine quand j'en connais une
8. Factoriser une expression du second degré
9. Choisir la méthode la plus rapide pour factoriser
10. Écrire les fonctions du second degré qui s'annulent en deux nombres donnés
11. Donner la somme et le produit des racines

**Parabole et variations**

12. Trouver le sommet et l'axe de symétrie d'une parabole
13. Dire si une fonction du second degré a un maximum ou un minimum
14. Dresser le tableau de variations d'une fonction du second degré
15. Comparer deux images par une fonction du second degré
16. Associer une parabole à son expression
17. Retrouver l'expression d'une fonction à partir de sa parabole
18. Lire sur une parabole les racines, le signe de a et celui du discriminant

**Équations**

19. Dire combien de solutions a une équation du second degré
20. Résoudre une équation du second degré
21. Choisir la méthode la plus rapide pour résoudre une équation du second degré
22. Trouver pour quelles valeurs de m une équation a deux solutions, une seule ou aucune

**Signe et inéquations**

23. Étudier le signe d'une expression du second degré
24. Lire le signe d'une fonction sur sa courbe
25. Résoudre une inéquation du second degré
26. Utiliser une inéquation pour comparer une parabole et une droite, ou trouver un ensemble de définition

**Problèmes et raisonnement**

27. Résoudre un problème concret avec une fonction du second degré
28. Distinguer une identité d'une équation
29. Dire si une lettre est une variable, une inconnue ou un paramètre
30. Reconnaître une condition nécessaire, une condition suffisante
31. Utiliser une contraposée

N° 14 (tableau de variations) : aucun modèle dans les séries du chapitre ; regarder `0113c53d`
« Variations et extremum d'une fonction du second degré » (1re spé, publié).
N° 8 : trouver deux entiers de somme et de produit donnés va dans « m'entraîner ».

## Les deux paquets de chaque objectif (étape 2)

**Formes : validé par David le 2026-12-27.** « Me tester » cache les indices.

1. Reconnaître une fonction du second degré, et sa forme
   - M'entraîner : `2871990c` (oui / non, trop facile pour valider), `44b58fce`, `64e53490`.
   - Me tester : **à créer** « parmi quatre expressions, cocher celles du second degré » ; `44b58fce`.
2. Développer une forme factorisée ou canonique
   - M'entraîner : (x − 3)² + 5 (variation 2 de `45e47034`) ; coefficient en fraction (variation 1 de `5d8d9436`).
   - Me tester : 2(x − 3)² + 5 (variation 1) ; 2(x − 1)(x + 4) (variation 3). **Découper `45e47034`.**
3. Forme canonique
   - M'entraîner : `4bbc0109` ; **à créer** « compléter x² − 6x = (x − …)² − … » ; variations 3 (b impair) et
     4 (depuis la forme factorisée) de `a9aece33`.
   - Me tester : a = 1 (variation 1), a ≠ 1 (variation 2). **Découper `a9aece33`.** Pas de fraction : le BO
     demande des « cas simples ».
4. Choisir la forme la plus pratique
   - M'entraîner : `b280b04b` (cinq questions fixes, sans nombres), `9e5c79e3` (montre le résultat, pas le choix).
   - Me tester, **3 à créer** : les trois écritures données avec des nombres, laquelle choisir pour résoudre
     f(x) = 0 / trouver le sommet / calculer f(0).

## Modèles à revoir

- « Factoriser un trinôme à l'aide de ses racines » (`604f83b7`) : 11 variations qui mélangent les cas
  (racines données ou non, factorisable ou non) → à découper.
- « Résoudre une équation du second degré » (`ab2bfc54`) : ses indices donnent souvent la méthode.
