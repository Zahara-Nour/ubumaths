---
title: Objectifs de « Résoudre quand l'inconnue est en exposant » (Tle complémentaires)
date: 2026-12-30
status: en cours, étape 5
---

# Objectifs du chapitre « Résoudre quand l'inconnue est en exposant : le logarithme » (Tle complémentaires)

## Reprendre ici

_Mis à jour le 2026-12-31._

- **État** : les 6 modèles neufs sont publiés, les 23 objectifs écrits en base et relus (2026-12-31). Retrait des 12 séries
  Applications et Problèmes validé par David ; fichier des séries à jour.
- **Prochaine action** : après les deux commandes de David, vérifier en base (18 séries, Bilan limité), puis étape 6.
- **En attente de David** : `retirer-series-remplacees.ts --fichier scripts/objectifs/chapitres/T_COMP-logarithme.json --publier`, puis
  `creer-series-chapitre.ts --fichier scripts/series/chapitres/T_COMP-logarithme.json --retoucher
8b1f4e69-f44c-4333-aa94-060084b7ac66 --publier`.
- **Pièges** : pas de croissance comparée ni de forme indéterminée en complémentaires. Beaucoup de modèles servent aussi à la
  Tle spé : ne pas les modifier sur place.
- **Worktree** : retiré au merge.

Démarche : skill `/objectifs-chapitre`. Pilote : [objectifs-chapitre-progress.md](objectifs-chapitre-progress.md).
Voisins : [Tle spé, logarithme](../archive/wip/objectifs-tspe-logarithme-progress.md),
[Tle complémentaires, continuité](../archive/wip/objectifs-tcomp-continuite-progress.md).

## Relevé en prod (2026-12-30)

- Un seul modèle de chapitre : `4d366932-a465-4c44-b969-b1fa00e60012`, en brouillon, aucune classe liée, aucun document,
  aucun objectif, section « Les exercices » (`28c981b8`) présente.
- 30 séries, en trois parties (la fonction logarithme ; calculer avec ln ; dériver et étudier).
- 15 points du programme : 10 attendus, 5 approfondissements.

## Étape 1 : la liste (validée par David le 2026-12-30, telle quelle)

**Calculer avec ln**

1. Calculer la valeur exacte d'une expression qui mélange ln et exponentielle
2. Exprimer un logarithme en fonction de logarithmes donnés
3. Écrire une expression sous la forme d'un seul logarithme
4. Comparer deux logarithmes et trouver le signe d'un logarithme

**Résoudre une équation ou une inéquation**

5. Résoudre une équation qui contient une exponentielle à l'aide de ln
6. Résoudre une équation qui contient des logarithmes
7. Résoudre une inéquation qui contient une exponentielle à l'aide de ln
8. Résoudre une inéquation qui contient des logarithmes

**Trouver un seuil ou une durée**

9. Trouver le plus petit entier n à partir duquel qⁿ dépasse un seuil ou passe en dessous
10. Trouver au bout de combien d'années une évolution à taux fixe dépasse un seuil ou passe en dessous
11. Trouver combien d'essais il faut pour avoir au moins un succès avec une probabilité donnée
12. Trouver une durée dans une évolution exponentielle : doublement, demi-vie, seuil

**Courbe et limites**

13. Trouver l'ensemble de définition d'une fonction qui contient ln
14. Reconnaître la courbe d'une fonction qui contient ln
15. Passer de la courbe de l'exponentielle à celle de ln
16. Trouver la limite d'une fonction qui contient ln

**Dériver et étudier une fonction**

17. Dériver une somme, un produit ou un quotient qui contient ln x
18. Dériver une fonction de la forme ln(u(x))
19. Trouver l'équation d'une tangente à la courbe d'une fonction qui contient ln
20. Dresser le tableau de variations d'une fonction qui contient ln
21. Dresser le tableau de variations complet d'une fonction qui contient ln, limites comprises
22. Trouver le nombre de solutions d'une équation f(x) = k quand f contient ln
23. Trouver le maximum ou le minimum d'une grandeur donnée par une fonction qui contient ln

### Points du programme

| Objectifs | Points (TCOMP-)                                 |
| --------- | ----------------------------------------------- |
| 1, 15     | 224                                             |
| 2, 3      | 226, 236                                        |
| 4, 14, 15 | 225                                             |
| 5, 7      | 237, 344 (reliés au chapitre « continuité »)    |
| 6         | 238                                             |
| 8         | 345                                             |
| 9, 10, 11 | 239                                             |
| 12        | 224, 237, 344                                   |
| 13        | 224, 342                                        |
| 16        | 338                                             |
| 17, 19    | 227                                             |
| 18        | 342                                             |
| 20 à 23   | 227, 342, et 231, 233 (chapitre « continuité ») |

Les 10 attendus sont couverts. Approfondissements, donc jamais objectifs : 240, 346, 241, 242 (démonstrations), 244 (Briggs).

### Écarts avec la liste de Tle spé (27 objectifs)

- Retirés : transformer des exponentielles (déjà objectifs 7 et 8 de « continuité ») ; second degré en eˣ ou ln x (pas au
  programme de complémentaires) ; limite qui mélange ln et puissances de x (croissances comparées, hors programme) ; convexité
  (chapitre d'après) ; échelle logarithmique (ajout lié au titre du chapitre de Tle spé).
- Ajouté : 11, nombre d'essais. Le chapitre « loi binomiale » vient avant ln et ne l'a pas ; `4ee9a359` est déjà dans la
  série « Seuils · Problèmes ».
- 21 et 22 : seulement des fonctions dont les limites se trouvent sans forme indéterminée.

## Étape 2 : les deux paquets

(vN = variation N, à partir de v0.) Proposés le 2026-12-30, variations lues ; chaque groupe porte sa date de validation. Les
« cas N » viennent des objectifs de Tle spé, niveau Tle spé seulement : repris tels quels. 6 modèles à créer en tout.

**Calculer avec ln : validé par David le 2026-12-30.** Rien à créer.

1. Valeur exacte, ln et exponentielle
   - M'entraîner : `1a57c0a4`.
   - Me tester : `630a64b6` (logarithme d'une exponentielle), `e2d18503` (exponentielle d'un logarithme).
2. Exprimer en fonction de logarithmes donnés
   - M'entraîner : `ffd5c051`, `d895cd63` (quelle propriété).
   - Me tester : `a262ac8c` (entier), `8113cf87` (quotient, inverse), `ddfd1528` (racine carrée).
3. Un seul logarithme
   - M'entraîner : `ffd5c051`, `8351767b`, `76b8d363`.
   - Me tester : `8351767b` (nombres), `76b8d363` (avec x), `841bba2a` (avec un entier seul).
4. Comparer, signe
   - M'entraîner : `86c59a05`.
   - Me tester : `a165b3c6` (comparer), `5e07e8ad` (signe).

**Résoudre une équation ou une inéquation : validé par David le 2026-12-30.** Rien à créer. `39162961`, `0fd649ce`, `37d08368` et `038b23bb` (regrouper des
exponentielles) ne sont pas pris : ln n'y sert pas, et le chapitre « continuité » les a déjà.

5. Équation avec une exponentielle
   - M'entraîner : `66f033c1`.
   - Me tester : `6899f581` (k > 0), `fd844501` (aucune solution).
6. Équation avec des logarithmes
   - M'entraîner : `d3301f2d` (v3 et v4 sur l'exponentielle), `6db86c85` (étapes).
   - Me tester : `91e0d2ba` (ln(ax + b) = c), `221032cf` (ln A = ln B), `c8b5923d` (somme, une racine à écarter).
7. Inéquation avec une exponentielle
   - M'entraîner : `f0a6ec4e`, `14036c68`.
   - Me tester : `a8bcf0ce` (k > 0), `44869432` (toujours ou jamais vraie).
8. Inéquation avec des logarithmes
   - M'entraîner : `14036c68`, `80c48f6c` (le sens change-t-il).
   - Me tester : `e87fcf36` (comparé à un nombre), `08e981de` (ln A < ln B).

**Trouver un seuil ou une durée : validé par David le 2026-12-30.** 1 modèle à créer.

9. Plus petit entier n
   - M'entraîner : `f1963ef2`, `a9e704c1` (étapes).
   - Me tester : `8f9dfa41` (0 < q < 1), `f2d8be1a` (q > 1).
10. Évolution à taux fixe
    - M'entraîner : `4f1e938f`.
    - Me tester : `91a6437f` (baisse), `245c57b7` (hausse).
11. Nombre d'essais
    - M'entraîner : `4ee9a359` (v4 en Python), et le modèle neuf.
    - Me tester, à créer : plus petit n pour « au moins un succès », en situation, p donné en pourcentage, en décimal ou par
      « une chance sur 6 ».
12. Durée dans une évolution exponentielle
    - M'entraîner : `28ede1b8`, `28359b03`.
    - Me tester : `582ace10` (doublement, demi-vie), `140e6b23` (seuil avec une constante).

**Courbe et limites : validé par David le 2026-12-30.** 1 modèle à créer.

13. Ensemble de définition
    - M'entraîner : `a6e58402`.
    - Me tester : `15d8787b` (affine), `9c5767dd` (trinôme), `e1f204bc` (deux conditions).
14. Reconnaître la courbe
    - M'entraîner : `74b103a8`, `490df4cd`, `2a99fcc6`.
    - Me tester : `490df4cd` (de l'expression à la courbe), `2a99fcc6` (de la courbe à l'expression).
15. De la courbe de l'exponentielle à celle de ln
    - M'entraîner : `9ad36217`.
    - Me tester : `b0da9c6d` (point symétrique), `8fc6d049` (lire ln k).
16. Limite
    - M'entraîner : `99326dee`, `a6b6db45`, `e49adb14`.
    - Me tester : `5bb28134` (en 0), `74dd9b90` (en +∞) ; **à créer** : ln d'une fonction, sans forme indéterminée.
      `f4b4d7cd` n'est pas pris : sa v0, ln((ax + b)/(cx + d)) en +∞, en demande une.

**Dériver et étudier une fonction : validé par David le 2026-12-30.** 4 modèles à créer. `7f13ca89` n'est pas pris (v4 : limite de (ln x)/x admise, puis à
factoriser), ni `056f5460`, `4711d0ab`, `7f3df268`, `f0d26ea3`, `10d80473` (croissances comparées).

17. Somme, produit, quotient
    - M'entraîner : `9de80159`, `723779c8`.
    - Me tester : `d69ee6e9` (somme), `f8f3e84a` (produit), `2b21ecee` (quotient).
18. ln(u(x))
    - M'entraîner : `ae42147e`, `00290647` (quelle formule).
    - Me tester : `bfcb67fa` (affine), `f46fe41a` (trinôme, exponentielle).
19. Tangente
    - M'entraîner et Me tester : `8c7f5a60` (avec ln x), `4641a239` (ln(u(x))).
20. Tableau de variations
    - M'entraîner : `447167a7` (étapes).
    - Me tester : `a3ea9303` (ax + b + k ln x), `4d583cfa` (produit, quotient, carré), `151fdfda` (ln d'un trinôme).
21. Tableau complet, limites comprises
    - M'entraîner : les deux modèles neufs.
    - Me tester, à créer : fonction monotone, comme 2x + 1 + 3 ln x ; fonction qui change de sens, comme (ln x)² − 4 ou
      ln(9 − x²).
22. Nombre de solutions de f(x) = k
    - M'entraîner : `2491dd75`, et les deux modèles neufs.
    - Me tester, à créer : fonction monotone sur ]0 ; +∞[ ; fonction qui change de sens sur un intervalle [a ; b], comme
      x − 3 ln x sur [1 ; 10].
23. Maximum ou minimum d'une grandeur
    - M'entraîner : `58845f60`.
    - Me tester : `4156508b` (ax + b + k ln x), `13c40343` (produit ou quotient).

## Étape 3 : les 6 modèles neufs (2026-12-30)

| Fichier                                               | Titre                                                                   | Variations |
| ----------------------------------------------------- | ----------------------------------------------------------------------- | ---------- |
| `tcomp-objectifs-logarithme-seuils/O11`               | Trouver le nombre d'essais pour avoir au moins un succès                | 4          |
| `tcomp-objectifs-logarithme-limites/O16d`             | Trouver la limite d'une fonction avec ln : cas 4                        | 5          |
| `tcomp-objectifs-logarithme-etudier/O21d` (monotone)  | Dresser le tableau de variations complet d'une fonction avec ln : cas 4 | 4          |
| `tcomp-objectifs-logarithme-etudier/O21e` (deux sens) | Dresser le tableau de variations complet d'une fonction avec ln : cas 5 | 4          |
| `tcomp-objectifs-logarithme-etudier/O22c` (monotone)  | Trouver le nombre de solutions de f(x) = k avec ln : cas 3              | 4          |
| `tcomp-objectifs-logarithme-etudier/O22d` (deux sens) | Trouver le nombre de solutions de f(x) = k avec ln : cas 4              | 3          |

- Les cas 1 à 3 (ou 1 et 2) de ces titres sont les modèles de Tle spé.
- Générateur et outils : `docs/wip/questions/objectifs-tcomp-logarithme/` (`g.py` garde les `id` déjà écrits).
- Contrôles : specs vertes ; 120 réponses de O11 et O22 recalculées sans les formules du générateur (`recalcul.py`) ; les 24
  variations vues au format iPhone, question et correction ; 48 mesures de largeur, rien ne dépasse ; une réponse juste et une fausse
  jouées à l'écran pour chaque modèle. `essai-du-lot.ts` sait maintenant remplir les signes et les flèches d'un tableau.
- Brouillons créés en prod par David le 2026-12-31 : O11 `8ea51154`, O16d `99db6bda`, O21d `79c2469c`, O21e `5e884521`,
  O22c `b44b6d6b`, O22d `b9ece38d`.
- Migration de rangement : question d'accès sans objet nouveau (ni règle, ni statut ne changent, un brouillon reste invisible des
  élèves).

## Étape 4 : le fichier des objectifs (2026-12-31)

`docs/wip/questions/objectifs-tcomp-logarithme/gen-objectifs.mts <racine> <sortie>` écrit
`scripts/objectifs/chapitres/T_COMP-logarithme.json` : 23 objectifs, 81 modèles, les 6 neufs tous utilisés. Il met d'office les séries
Applications et Problèmes dans `seriesRemplacees` : proposition validée à l'étape 5.

## Étape 5 : séries retirées (validé par David le 2026-12-31)

Les 12 séries Applications (9) et Problèmes (3), rattachées à ce seul chapitre, sans évaluation, devoir, séance ni jeu. Restent 18
séries. Trois de leurs modèles ne sont dans aucun objectif, mais restent dans un Bilan : `04f3fc54` (allure des courbes de
référence), `50feeefd` (dérivées de eᵘ, ln u, u²), `7f13ca89`. Ce dernier admet dans sa v4 la limite de (ln x)/x, hors programme ici :
le Bilan « Dériver et étudier » (`8b1f4e69`) est limité à ses variations 0 à 3.
