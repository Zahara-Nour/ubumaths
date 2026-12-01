# Relevé — automatismes du lycée, bloc « statistiques »

> Chantier `automatismes-lycee-statistiques` ([journal](automatismes-lycee-statistiques-progress.md)). Relevé du
> 2026-12-01 : prod en lecture seule (MCP) et exercices `1A-S01` à `1A-S04` de l'autre plateforme (les 36,
> copie locale, lus par 3 agents ; verdicts décisifs relus en prod variation par variation ; idées seulement).
> Numéros de variation : v0 = première.

## Les lignes du BO

| Ligne | Classe       | Texte                                                                                                                                                                    |
| ----- | ------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| L1    | 2de          | Lire et commenter des graphiques usuels : diagramme en barres ; circulaire, semi-circulaire ; courbe, nuage de points                                                    |
| L2    | 2de          | Calculer et interpréter des indicateurs (moyenne, médiane, quartiles) selon la présentation : données brutes, regroupées par classes, représentations graphiques         |
| L3    | 2de          | Comparer des distributions à l'aide de boîtes à moustaches                                                                                                               |
| L4    | 1re spé, gén | Lire un graphique, un histogramme, un diagramme en barres ou circulaire, un diagramme en boîte ou toute autre représentation (origine du repère, graduations, échelles…) |
| L5    | 1re spé, gén | Passer du graphique aux données et vice-versa                                                                                                                            |
| L6    | 1re spé, gén | Calculer et interpréter des indicateurs statistiques pour une série statistique                                                                                          |

`2.md` l. 229 à 238, `1_SPE.md` et `1_GEN.md` l. 185 à 189 (§ Automatismes). T_SPE et T_COMP n'ont pas de
liste propre : elles reprennent celle de 1re.

## Renvois en prod (MCP, 2026-12-01)

Dans les six listes 2, 1_SPE, 1_GEN, 1_TECHNO, T_SPE, T_COMP (sauf mention) :

- L1 : 5-077, 5-096, 5-110, 5-111 (lire) ; 5-135, 5-137, 5-138, 5-143 (interpréter).
- L2 : 4-039 (moyenne pondérée, données brutes comprises), 4-040, 4-077 (médiane), 3-029, 3-056 (quartiles,
  médiane d'un tableau ou de barres), 5-139 (interpréter la moyenne), 2-380, 2-381, 2-481, 2-482 (classes),
  2-402 (interpréter les quartiles), 2-375 (effectifs et pourcentages).
- L3 : 3-062 (lire une boîte), 2-484 (comparer sur des représentations).
- L4 à L6 (1re et Tle seulement) : 2-372 (histogramme), 5-112, 5-113, 5-114 (représenter), 2-370 (écart
  type), 2-382, 2-483 (comparer deux séries).

Toutes ces lignes ont un renvoi et un modèle publié. **Points voisins dans aucune liste du lycée** (renvois
possibles, voir « Questions de structure ») :

| Point | Texte                                             | Modèle publié           | Exercices qui y mènent                     |
| ----- | ------------------------------------------------- | ----------------------- | ------------------------------------------ |
| 2-371 | Influence sur la moyenne de l'ajout ou du retrait | `a4de4154` (3 var.)     | S02-3, S02-10                              |
| 2-479 | Influence sur la médiane de l'ajout ou du retrait | `3c411c3b` (3 var.)     | S02-9, S02-10                              |
| 2-480 | Polygone des fréquences cumulées                  | `7a56029d` (4 var.)     | S04-6 (« toute autre représentation », L4) |
| 4-041 | Calculer l'étendue (liste de 3e seulement)        | `4604b429` (4 var.)     | S02-10 ; étendue lue sur une boîte         |
| 5-080 | Moyenne simple (listes de 4e et 3e)               | `c73289f0`, `087c7c9c`  | S02-8                                      |
| 5-079 | Choisir une représentation adaptée                | `ccb8407b` (5 var., 5e) | S01-5 (L5)                                 |

Verdicts : ✅ couvert · 🟡 variation d'un modèle publié · ❌ modèle neuf · 🚀 hors programme · 🔧 outil manquant.

## Exercice par exercice

### S01 — lire et interpréter des graphiques (L1, L4, L5)

- S01-1 (données → choisir le bon diagramme circulaire parmi 4 dessins) : 🟡 `9852d62c` (angle d'un secteur,
  sens données → figure). 🔧 un ` ```circulaire ` comme choix de QCM : le choix accepte horloge, collection,
  monnaie, cubes (taille réduite pour chacun, `MultipleChoiceInput`), rien pour un diagramme ; à essayer
  avant de le dire manquant.
- S01-2 (diagramme circulaire de 6 tranches d'âge, proportion « a ans et moins / moins de a ans / plus de… »,
  en %) : 🟡 `86e43598` (v0 et v1 lisent un seul secteur) : cumul de secteurs, piège inclus/strict.
- S01-3 (barres, « combien ont fait au plus / au moins s exercices ») : 🟡 `98db0948` (v0 à v2 : barre la plus
  haute, une barre, total) : effectif cumulé.
- S01-4 (circulaire avec angles, « n élèves choisissent X ») : ✅ `9852d62c` v1 et `593cb70b` v2.
- S01-5 (choisir barres / circulaire / histogramme / nuage) : 🟡 `ccb8407b` (5e, 3 choix sans histogramme) :
  cas « classes » (histogramme) et « deux grandeurs mesurées » (nuage).
- S01-6 (histogramme à classes d'amplitudes inégales, un carreau = k habitants) : 🚀 le BO de 2de dit
  « classes de même amplitude » (`2.md` l. 587) ; le bloc `histogramme` sait les amplitudes différentes
  (aire proportionnelle). Modèle neuf sans point, pour les meilleurs, si David le veut.
- S01-8 (boîte, « quelle affirmation est vraie ») : ✅ `1bd7378d` v0 à v3.
- S01-10 (barres empilées, année où une couche est la plus faible) : ❌ 🔧 aucun bloc ne fait les barres
  empilées (`barres` : une valeur par barre).
- S01-11 (courbe de taux d'évolution annuels, « en [année], X augmente/diminue de t % ») : ❌ aucun modèle ne
  lit un taux d'évolution sur un graphique ; réponse chez nous : l'année, un choix « augmente / diminue », le
  taux (ou un seul nombre signé). Recoupe le bloc « évolutions » (publié).
- S01-12 (deux courbes, deux axes verticaux) : ❌ 🔧 ni `courbe` ni `stat-chart` n'ont de second axe vertical.

### S02 — indicateurs (L2, L6)

- S02-1 (médiane de 5 à 10 valeurs non triées, cas pair) : ✅ `b2908d52` (règle `range` pour le cas pair).
- S02-2 (Q1 ou Q3 d'une liste de 5 à 10 valeurs) : 🟡 `acaa7317` (v0 à v2 : tableau ou barres, jamais une liste).
- S02-3 (valeur à ajouter pour que la moyenne soit M) : 🟡 `a4de4154` (sens inverse de v0).
- S02-4 (note manquante de coefficient 2 ou 3 pour une moyenne visée, « impossible » si > 20) : 🟡 `c2497d96`
  (v3 calcule la moyenne à coefficients, jamais la note manquante).
- S02-5 (moyenne d'une série en 2 classes, par les centres) : ✅ `90e2e7d8`.
- S02-6 (deux séries de 3 valeurs : mêmes moyenne et médiane ? l'une, l'autre, aucune) : ❌ aucun modèle ne fait
  calculer les deux indicateurs sur des valeurs brutes pour comparer (`893eb3cd`, `6b2b7055` donnent les
  indicateurs tout faits).
- S02-7 (deux séries de 4 valeurs, moyenne et écart type comparés) : 🟡 `893eb3cd` (indicateurs donnés) ou
  `ef92701a` (écart type d'une série) : séries brutes, moyennes égales.
- S02-8 (moyenne simple) : ✅ `c73289f0`, `087c7c9c` (5-080, hors des listes du lycée), `c2497d96` v2.
- S02-9 (note à ajouter pour que la médiane soit M, réponse en intervalle) : 🟡 `3c411c3b` (sens inverse).
- S02-10 (deux valeurs remplacées : la moyenne, l'étendue ou la médiane augmente ?) : 🟡 trois variations :
  `a4de4154` (moyenne, comme v2), `3c411c3b` (médiane), `e4d9eb0f` ou `4604b429` (étendue).
- S02-11 (moyenne d'un tableau d'effectifs) : ✅ `c2497d96` v0.
- S02-12 (médiane d'un tableau d'effectifs, n pair compris) : ✅ `96992ea8` v0 à v4 ; tirage d'un n pair à
  vérifier en phase 0 (`question:specs --apercu`).

### S03 — boîtes à moustaches (L2, L3)

- S03-1 (écart interquartile lu sur une boîte) : 🟡 `1bd7378d` (v1 lit Q1 et Q3, v2 l'étendue ; jamais Q3 − Q1).
- S03-2 (pourcentage de valeurs entre deux repères de la boîte : 25, 50, 75 %) : 🟡 `1bd7378d`.
- S03-3 (médiane lue sur une boîte) : ✅ `1bd7378d` v0.
- S03-4 (deux boîtes, quelle affirmation est vraie, dont minimums et maximums) : 🟡 `b73677c8` (v0 à v3 :
  médiane, étendue, écart interquartile, « au moins quel pourcentage »).

### S04 — calculs sur un graphique (L4, L5, L6)

- S04-1 (effectif total d'un diagramme en barres) : ✅ `98db0948` v2.
- S04-2, S04-3 (pourcentage d'une barre, puis de « au moins la moyenne ») : 🟡 `98db0948` (aucun pourcentage).
- S04-4 (médiane d'un diagramme en barres) : ✅ `96992ea8` v1.
- S04-5 (moyenne d'un diagramme en barres) : ✅ `c2497d96` v1.
- S04-6 (Q3 lu sur des barres de fréquences cumulées, valeurs discrètes) : 🟡 `7a56029d` (polygone par classes) ;
  la forme « barres cumulées » est faisable avec ` ```barres ` en pourcentages.
- S04-7 (proportion « au plus / au moins k », barres, fraction) : 🟡 `98db0948` (même variation que S01-3, en
  proportion).
- S04-8 (amplitude thermique max − min sur une courbe, minimum parfois négatif) : 🟡 `6f3c6c5f` (v0 lit une
  hauteur).
- S04-9 (fréquence d'une catégorie sur un diagramme en barres) : ✅ `21ebfb57` v3, v4 (barres d'animaux).
- S04-10 (circulaire sans étiquettes, effectif d'un quart ou de trois quarts de N) : 🟡 `86e43598` (v1 : effectif
  depuis des pourcentages affichés) ou `593cb70b` (v0, v1 : fraction, sans étiquettes).

## Bilan

- ✅ couverts : 13 (S01-4, S01-8, S02-1, S02-5, S02-8, S02-11, S02-12, S03-3, S04-1, S04-4, S04-5, S04-9 ; S01-1
  pour le calcul seul).
- 🟡 variations de publiés : 19 cas sur 13 modèles (`9852d62c`, `86e43598`, `98db0948`, `ccb8407b`, `acaa7317`,
  `a4de4154`, `c2497d96`, `893eb3cd`, `3c411c3b`, `e4d9eb0f`, `1bd7378d`, `b73677c8`, `7a56029d`, `6f3c6c5f`).
- ❌ modèles neufs : S02-6 (moyenne et médiane de deux séries brutes), S01-11 (taux d'évolution lu sur une
  courbe) ; S01-10 et S01-12 attendent un outil.
- 🚀 hors programme : S01-6 (classes d'amplitudes inégales).
- 🔧 outils : barres empilées, second axe vertical, diagramme circulaire comme choix de QCM (à essayer).
- Aucun point ⚙ : chaque ligne a déjà ses points ; les cas en plus sont des variations.
