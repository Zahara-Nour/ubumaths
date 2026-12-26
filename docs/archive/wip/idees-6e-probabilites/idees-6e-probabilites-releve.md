# Relevé « Probabilités » de 6e (2026-11-29)

Chantier [`idees-6e-probabilites`](idees-6e-probabilites-progress.md). Lecture des exercices 6P2 de l'autre
plateforme (copie locale, code lu, `-old` ignorés), comparés à nos modèles de prod (MCP, lecture seule). BO :
`src/lib/server/programmes/transcriptions/cycle-3/6-donnees.md` (§ Les probabilités) ; bornes :
`docs/systeme/programmes/bornes/cycle3.md` (6-186 : entre 0 et 1, impossible = 0, certain = 1 ; 6-187 : résultat
en fraction, décimal ou pourcentage, « 3 boules noires sur 10 » ; 6-188 : rien de propre).

Le BO de 6e : « passer de la traduction d'une probabilité en termes de chances (a chances sur b) à son expression
par le nombre égal au quotient a/b, qui peut s'exprimer comme une fraction, un nombre décimal ou un pourcentage » ;
le vocabulaire (expérience, issue, univers, évènement) n'est **pas attendu** de l'élève.

Leur rubrique compte **3 exercices** : 6P2A, 6P2B, 6P2B-1.

## Nos points et nos modèles (prod, 2026-11-29)

| Point                                   | Modèles                                                                                                                                |
| --------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------- |
| 6-186 Probabilité entre 0 et 1          | 78dcb478 (2 var. : quel nombre ne peut pas être une probabilité, en choix ; sac de boules toutes rouges → 1 ou 0)                      |
| 6-187 Calculer en équiprobabilité       | 101cd4bd (4 var., **dé seulement** : un nombre, un nombre absent → 0, pair, multiple de b ; `acceptDecimal`)                           |
| 6-188 Fréquence et probabilité          | 4290259a (fréquence d'apparition sur 4 à 9 lancers)                                                                                    |
| CM1-125 / CM1-126 Vocabulaire, comparer | ae90499d (impossible, possible, certain), 63675a23 (ranger trois tirages, roue en `partage`)                                           |
| CM2-111 / CM2-112 « a chances sur b »   | 07fdaf1b (dé, sac de 3 couleurs, roue, jeu de 52 cartes), 0f60db1a                                                                     |
| 5-083 (5e)                              | 5d0dc0e5 (dé, sac de 3 couleurs, lettres d'un mot, en fraction), f4f0d076 (en décimal **ou** en pourcentage, deux variations séparées) |

Aucun modèle de 6e ne tire dans un **sac** (seul le dé), ni ne demande la **même probabilité sous trois écritures**,
ni ne **place** un évènement sur l'échelle de 0 à 1.

## Les exercices

| Id     | Ce qu'on demande (plages lues dans le code)                                                                                                                                                                                                                                                                                                                                                                                                 | Forme chez eux                                        | Nos modèles                              | Verdict                                                                                                        | Fiche |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- | ---------------------------------------- | -------------------------------------------------------------------------------------------------------------- | ----- |
| 6P2A   | Placer 4 évènements A à D sur un segment gradué 0, ½, 1 (et/ou les mots « impossible » à « certain ») : un de probabilité 0 ou 1 (licorne en sortant du collège, point à 4 cm sur un cercle de rayon 4 cm…), un sous ½ (loto, neige à Nice en juillet, une carte donnée, 1 rouge et 3 vertes, un nombre sur un dé à m faces), un à ½ (pile, carte rouge), un au-dessus de ½ (pluie en Bretagne, âge du président, « au moins n » sur un dé) | dessin sur papier, non interactif                     | 78dcb478, ae90499d (CM1), 63675a23 (CM1) | ❌ placer sur l'échelle de 0 à 1 n'existe pas en 6e ; ✅ le vocabulaire seul est au CM1                        | F1    |
| 6P2B   | Sac de 2 couleurs, probabilité tirée parmi 1/2, 1/4, 3/4, 1/5 à 4/5, 1/10, 3/10, 7/10, 9/10 : la probabilité de l'une des couleurs, **en fraction, en décimal et en pourcentage** (trois cases)                                                                                                                                                                                                                                             | 3 cases (fraction égale acceptée ; décimal seulement) | 101cd4bd (dé), f4f0d076 (5e)             | 🟡 une écriture à la fois chez nous, et en 5e ; les trois écritures du même nombre sont l'objectif du BO de 6e | F2    |
| 6P2B-1 | Un frigo, une urne, un paquet de bonbons… : 5 sortes, effectifs 2 à 5, 2 à 7, 2 à 6 (pair), 3 à 6, 2 à 5 (total 11 à 29). (a) et (b) la probabilité d'une sorte ; (c) celle de **ne pas** tomber sur une sorte ; (d) celle de tomber sur une sorte **ou** une autre                                                                                                                                                                         | 4 cases, fraction                                     | 101cd4bd (dé), 5d0dc0e5 (5e)             | ❌ en 6e : ni sac, ni « ne pas », ni « ou »                                                                    | F3    |
| 6P2B-1 | Niveau ≤ 4 (option) : est-ce une expérience aléatoire, quelles issues, issues qui réalisent un évènement, évènement contraire                                                                                                                                                                                                                                                                                                               | texte libre                                           | 19b2b250, 5081e180 (CM1), c8ea1f9a (CM2) | ✅ au CM ; vocabulaire non attendu en 6e                                                                       | R     |

## Ce que leur format fait et pas le nôtre

Rien à ajouter à la liste des outils manquants : notre format fait mieux pour chaque idée.

- **Placer sur l'échelle** (6P2A) : chez eux, sur papier. Chez nous, ` ```associer ` (un évènement → une zone) et
  ` ```line ` avec `placer:` (la valeur exacte, sur une droite graduée en quarts, cinquièmes ou dixièmes), tous deux
  jugés.
- **Trois écritures** (6P2B) : `requiredForm: fraction` sur la première case, motif `n:number` sur la deuxième
  (à vérifier à l'écriture : une fraction y est refusée), `$?~\%$` sur la troisième.

## Évènements laissés

Les évènements de 6P2A dont la probabilité est **une opinion** (neige à Nice en juillet, pluie en Bretagne le
12 juillet, âge du prochain président, loto sans nombre) ne sont pas repris : une zone de l'échelle se justifie par
un calcul ou par « impossible / certain ». On garde le dé, la pièce, le sac, la carte, le point sur un cercle.
