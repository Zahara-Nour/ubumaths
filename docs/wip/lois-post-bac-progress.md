# Chantier `lois-post-bac` — lois, tests et graphiques statistiques post-bac dans l'Atelier

## Reprendre ici

_Mis à jour le 2026-12-06, ouverture du chantier (aucune PR)._

- **État** : cadrage validé par David (décisions D1 à D5 ci-dessous), aucun code.
- **Prochaine action** : phase 0 du lot 1 (Poisson, Student, khi-deux, quantiles, aire coloriée) : comportements en français (nominal / limite / erreur), à faire valider avant de coder.
- **En attente de David** : trancher les 28 représentations graphiques sur la page à cocher https://claude.ai/artifact/9gGAhooTwtW1HnUDqNwuaa (D4 et D5 déjà reportés) ; je relis ensuite ses choix dans la base de la page et les écris ici.
- **Pièges en cours** : R (`extern/r-source`) est sous GPL : lire et comparer les nombres, ne rien copier ni traduire ligne à ligne ; repartir des articles cités en tête des fichiers de `src/nmath/`.
- **Worktree / branche** : aucun pour l'instant.

## Décisions de cadrage (David, 2026-12-06)

- **D1 — Variance** : on propose les deux, σ (division par n, celle du programme, décision du 2026-09-16) **et** s (division par n − 1, l'écart type d'échantillon), comme les calculatrices.
- **D2 — Tests et « l'Atelier ne valide pas »** :
  - sans seuil donné, la p-valeur et sa lecture, sans conclusion (« si H₀ était vraie, un écart au moins aussi grand arriverait dans 1,2 % des cas environ ») ;
  - avec un seuil donné par l'élève (`au seuil 5 %`), la règle de décision appliquée : « p ≈ 0,012 < 0,05 : au seuil de 5 %, on rejette H₀ » ;
  - jamais de phrase sur le monde réel (« donc le traitement est efficace ») ; jamais « on accepte H₀ », toujours « on ne rejette pas H₀ ».
- **D3 — Ordre** : lot 1 = lois de Poisson, Student, khi-deux, avec les quantiles de toutes les lois, et l'aire coloriée sous la courbe ; lot 2 = tests (proportion, Student à un et deux échantillons et apparié, khi-deux d'adéquation et d'indépendance branché sur `.croiser`), intervalles de confiance. Ensuite : hypergéométrique, Fisher, gamma, bêta.
- **D4 — Graphiques** : à faire, dans l'ordre : aire coloriée sous la courbe ; histogramme d'une liste avec choix des classes ; boîtes à moustaches côte à côte ; théorème central limite en simulation. Plus tard si besoin : diagramme quantile-quantile, fonction de répartition observée. Écartée : la courbe de densité lissée (réglage de largeur, confusion avec la densité d'une loi).
- **D5 — Hors champ** : modèles linéaires complets, ANOVA, séries temporelles, classification.

## Références

Liste complète et règle des licences : [extern/repos.md](../../extern/repos.md) § « Statistiques et probabilités ». **On ne copie ni ne traduit aucun code, même sous licence permissive : on s'inspire des idées et on réimplémente** (David, 2026-12-06).

- Pour les calculs : R (`extern/r-source/src/nmath/`, tests dans `src/library/stats/R/`), stdlib-js, SciPy, Boost.Math (sa doc explique les méthodes), jStat, simple-statistics. Valeurs de référence pour les tests.
- Pour la pédagogie et la présentation : calculateur de probabilités de GeoGebra (aire coloriée), StatKey (tests par simulation, idée pour plus tard), Seeing Theory, jamovi et JASP (présentation d'un test), appli Probabilités NumWorks.
- Existant : [docs/systeme/statistiques.md](../systeme/statistiques.md), [docs/systeme/atelier.md](../systeme/atelier.md).

## Historique

- 2026-12-06 : ouverture, cadrage D1 à D5 ; références clonées dans `extern/` ; inventaire de 28 représentations graphiques publié en page à cocher. Le bloc `loi` colorie déjà un événement écrit (bornes fixes) : la nouveauté de l'aire coloriée est le glissement des bornes.
