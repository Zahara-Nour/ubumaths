# Relevé « Statistiques » de Seconde (2026-11-29)

Chantier [`idees-2de-statistiques`](idees-2de-statistiques-progress.md). J'ai lu le code des 19 exercices 2S de
l'autre plateforme, dans la copie locale (les `Old` sont ignorés ; 2S20-1, 2S20-2 et 2S20-3 héritent d'exercices
de 3e et de 4e, lus aussi). Deux agents (Sonnet) ont fait la première lecture ; j'ai revérifié dans leur code et
dans nos variations de prod (MCP, lecture seule) les verdicts qui mènent à une fiche. BO :
`src/lib/server/programmes/transcriptions/2.md` (« Statistiques et probabilités ») ; bornes :
`docs/systeme/programmes/bornes/lycee/2de.md` (pas de variance en 2de ; quartiles : convention de 3e, c4-2).

## Nos modèles (prod, 2026-11-29)

En 2de, chaque point de statistiques a déjà son modèle, souvent avec **une seule** variation : 2-369 ba0925ce,
2-370 ef92701a, 2-371 a4de4154, 2-372 7ca1d2da, 2-375 5b3bef9f, 2-380 03d8f171, 2-381 b7c71958, 2-382 893eb3cd,
2-383 eb0dcd85, 2-384 ba16b4f4, 2-385 ed96107e, 2-386 89e928a4, 2-402 82ba1365, 2-479 3c411c3b, 2-480 7a56029d,
2-481 90e2e7d8, 2-482 8d94fd69, 2-483 6b2b7055, 2-484 b73677c8, 2-485 d64946e4, 2-486 62105594, 2-487 b6ab5599.
Au collège : 3-028 6acde723 (ECC), 3-029 acaa7317 (quartiles), 3-056 96992ea8 (médiane), 3-062 1bd7378d (boîte),
4-039 c2497d96, 4-040 b2908d52, 4-041 4604b429 (étendue), 4-045/3-032 5c092e43 (tableur), 5-111 593cb70b,
5-113 9852d62c, 5-138 86e43598 (circulaire), 5-134 21ebfb57 (fréquence).

Vérifié dans les variations :

- 7a56029d (polygone des fréquences cumulées) : v1 « quel pourcentage a duré moins de … », v2 « lis une valeur
  de la médiane ». **Ni Q1, ni Q3, ni écart interquartile.**
- ef92701a (écart type) : séries brutes de 5 ou 8 valeurs, moyenne donnée ; **jamais de tableau d'effectifs,
  jamais la moyenne à calculer**.
- 6acde723 (ECC) : v1, v2 l'ECC d'une valeur, v3 « au moins 3 ». **Jamais « moins de k »** (strict).
- 4604b429 (étendue) : tableau, effectifs, barres. **Aucune courbe** (le bloc ` ```courbe ` sait pourtant tracer
  une courbe de données : `données: (1 ; 4) ; …`).
- 593cb70b / 9852d62c / 86e43598 : cercle entier ; jamais l'angle donné pour trouver un pourcentage. Le bloc
  ` ```circulaire ` ne sait pas faire de **demi-disque** (rien dans `stat-chart-parser.ts`).
- 82ba1365 v2 : « une série compte n valeurs et Q1 = q, au moins combien de valeurs ≤ q » : l'idée « au moins
  3 mois sur 12 » de 2S21-2 y est déjà.
- Aucun modèle, à aucun niveau, sur le vocabulaire (population, caractère, qualitatif / quantitatif).

## Les exercices

| Id              | Ce qu'on demande (plages lues dans le code)                                                                                                                | Forme chez eux                          | Nos modèles                               | Verdict                                                                       |
| --------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------- | ----------------------------------------- | ----------------------------------------------------------------------------- |
| 2S10-1          | Tableau croisé 2×2 avec totaux, 5 quadruplets fixes, 4 cases données sur 9 ; tout compléter puis une proportion en % (cellule / total, / ligne, / colonne) | tableau à compléter + case %            | 89e928a4, ed96107e, 62105594, b6ab5599    | ✅ (gestes séparés chez nous)                                                 |
| 2S11-1          | Probabilités sur un tableau croisé (entreprise de 120 à 180 personnes) : P(F∩C), P(F∪C), conditionnelle                                                    | 3 cases fraction                        | cf548ea1, f3e68e4b, 4016b05c (probas 2de) | hors rubrique : relève des probabilités (2P, libre)                           |
| 2S20-1 (3S12)   | Barres de 5 à 7 espèces, effectifs 2 à 10 distincts : effectif, fréquence en % (à 0,1), sommes de catégories                                               | 4 cases                                 | 21ebfb57 v1 à v5                          | ✅                                                                            |
| 2S20-2 (4S11-1) | Médiane : 1 ou 2 dés, N jusqu'à 2000 en effectifs ; 7 à 12 notes brutes non rangées ; températures d'un mois (28 à 31 valeurs)                             | une case (intervalle accepté si N pair) | b2908d52 v1 à v3 (5, 7, 8), 96992ea8      | ✅ (séries plus longues seulement)                                            |
| 2S20-3 (3S14-0) | Étendue de 8 à 12 notes brutes ou d'un mois de températures                                                                                                | une case                                | 4604b429 v1 à v3                          | ✅                                                                            |
| 2S20-4          | Courbe des fréquences cumulées de 100 individus (5 à 8 points, salaires, haricots, âges) : lire Q1, Q3, puis l'EIQ ; lecture tolérée                       | 3 cases, réponse dans un intervalle     | 7a56029d v1, v2                           | 🟡 Q1, Q3 et EIQ jamais lus sur le polygone → **F1**                          |
| 2S20-5          | Médiane, Q1 ou Q3 d'un tableau d'effectifs de 5 valeurs (péage, CDI, enfants, buts)                                                                        | une case                                | 96992ea8, acaa7317                        | ✅                                                                            |
| 2S20-6          | Papier : construire un diagramme en bâtons (N = 1600 à 2400), puis médiane, Q1, Q3 et leur interprétation                                                  | papier                                  | 79b46762 (barres à construire), acaa7317  | ✅                                                                            |
| 2S20-7          | Tableur simulé : population étudiée, caractère, qualitatif / quantitatif, formule `=B2/$B$n` à recopier                                                    | 4 listes déroulantes                    | aucun (vocabulaire) ; 5c092e43 sans `$`   | ❌ vocabulaire → **F5** ; référence absolue → **F6**                          |
| 2S20-8          | Papier : ECC, fréquences, FCC en % ; « combien au plus k » ; « proportion de moins de deux » = au plus un                                                  | papier                                  | 6acde723 v1 à v3                          | 🟡 « moins de k » (strict) absent → **F4**                                    |
| 2S20-9          | Moyenne estimée d'une série en 5 classes (amplitude 10 ou 20, 40 individus), par les centres                                                               | une case                                | 90e2e7d8                                  | ✅                                                                            |
| 2S20-10         | Moyenne, variance, écart type d'une série à effectifs (5 valeurs, effectifs 1, k, 6, k, 1) avec un tableau de calcul guidé                                 | tableau à compléter + 3 cases           | ef92701a v1, v2 (séries brutes)           | 🟡 série en effectifs, moyenne à calculer → **F3** ; variance hors bornes 2de |
| 2S20-11         | Série à effectifs (7 valeurs, N = 40) : étendue, Q1, Q3, EIQ                                                                                               | 4 cases                                 | 4604b429, acaa7317, 6b2b7055 v1           | 🟡 EIQ jamais calculé depuis un tableau d'effectifs → **F2**                  |
| 2S20-12         | Diagramme en bâtons (N = 90 à 150) : compléter le tableau, médiane, moyenne                                                                                | tableau + 2 cases                       | 96992ea8 v2, c2497d96                     | ✅                                                                            |
| 2S20-13         | Circulaire d'un alliage (pourcentages décimaux) : angle → pourcentage, pourcentage → angle                                                                 | 2 cases                                 | 9852d62c, 593cb70b, 86e43598              | 🟡 angle → % absent → **F7**                                                  |
| 2S20-14         | Diagramme **semi-circulaire** (4 secteurs) : angle → proportion (÷ 180), angle → effectif, angle manquant                                                  | case ou QCM                             | aucun                                     | ❌ demi-disque impossible chez nous → **outil** (F8)                          |
| 2S20-15         | Courbe de 7 points (température, randonnée, marée, fréquentation, valeurs négatives possibles) : caractère étudié, min ou max, étendue                     | liste + 2 cases                         | 4604b429 (tableau seulement)              | ❌ étendue lue sur une courbe → **F9**                                        |
| 2S21-1          | Deux classes, même moyenne, écarts types différents (5 notes symétriques) : calculer, puis comparer en phrase                                              | rédaction                               | 893eb3cd, ef92701a v3                     | ✅ (le calcul : F3)                                                           |
| 2S21-2          | Deux boîtes de précipitations sur un axe : apparier au climat, étendue, EIQ, « au moins 3 mois sous le seuil », Q3 de l'une face à la médiane de l'autre   | rédaction                               | b73677c8 v1 à v3, 1bd7378d, 82ba1365 v2   | 🟡 Q3 de l'une face à la médiane de l'autre → **F10**                         |

## Décompte

19 relevés : ✅ 10 · 🟡 6 · ❌ 2 · hors rubrique 1 (2S11-1, aux probabilités).

## Ce que leur format fait et pas le nôtre

- **Diagramme semi-circulaire** (2S20-14) : notre ` ```circulaire ` dessine un disque entier. Les bornes de 5e
  le citent (« diagramme semi-circulaire aussi », 5-111 et 5-113). → outil (F8).
- **Réponse acceptée dans un intervalle** (lecture tolérée sur une courbe, 2S20-4) : chez nous, on pose la
  lecture sur un sommet du polygone, la réponse est exacte (F1). Pas d'outil.
- **Tableau de calcul guidé** (2S20-10) : `effectifs` a des lignes fixes (effectifs, fréquences, cumulés). Je ne
  le propose pas : la question qui compte est l'écart type, posée en une case (F3).
- Listes déroulantes « Choisir… » : notre ` ```choix ` fait l'affaire.
