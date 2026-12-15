# Dépôts tiers

Dépôts clonés dans `extern/` pour inspiration et comparaison. Leur contenu est ignoré par git ; seule cette liste est versionnée.

`pnpm extern:sync` clone ce qui manque et met à jour le reste. Seules les lignes qui commencent par une URL `https://` (éventuellement précédée de `- `) sont lues : le reste est libre (notes, raisons de l'intérêt).

- https://github.com/arnog/mathlive.git
- https://github.com/cortex-js/compute-engine.git
- https://github.com/excalidraw/excalidraw.git
- https://github.com/rough-stuff/rough.git
- https://github.com/tldraw/tldraw.git
- https://github.com/UpsilonNumworks/Upsilon.git
- https://github.com/hakimel/reveal.js.git
- https://github.com/Kozea/WeasyPrint.git
- https://forge.apps.education.fr/sesamath/sacoche.git
- https://forge.apps.education.fr/sesamath/mathgraph.git
- https://github.com/dgpad/dgpad.git
- https://github.com/OpenBoard-org/OpenBoard.git
- https://github.com/typst/typst.git
- https://github.com/Zahara-Nour/new-tinymath.git — ancien site UbuMaths (TinyMath)
- https://github.com/Navadra/navadra-jeu.git — jeu Navadra d'origine (chantier navadra)

## Statistiques et probabilités (chantier `lois-post-bac`)

⚠️ **Règle (David, 2026-12-06)** : on respecte les licences. On ne copie ni ne traduit aucun code de ces dépôts, même sous licence permissive. On s'inspire de leurs idées et des articles qu'ils citent, puis on réimplémente nous-mêmes. Ils servent aussi de référence pour comparer les nombres.

- https://github.com/wch/r-source.git — R (miroir en lecture, GPL) : lois (`src/nmath/`), tests (`src/library/stats/R/`), graphiques (`src/library/graphics/`).
- https://github.com/stdlib-js/stdlib.git — stdlib-js (Apache 2.0) : plus de cinquante lois (densité, répartition, quantile, tirage), méthodes documentées (`lib/node_modules/@stdlib/stats/base/dists/`).
- https://github.com/scipy/scipy.git — SciPy (BSD) : `scipy/stats/`, modèle d'interface des lois et de la réponse d'un test.
- https://github.com/boostorg/math.git — Boost.Math (licence Boost) : la doc explique loi par loi la méthode et sa précision (`doc/distributions/`).
- https://github.com/jstat/jstat.git — jStat (MIT) : lois et tests en JavaScript, petit et lisible.
- https://github.com/simple-statistics/simple-statistics.git — simple-statistics (ISC) : statistiques descriptives et quelques tests en JavaScript.
- https://github.com/seeingtheory/Seeing-Theory.git — Seeing Theory (université Brown) : animations des lois et du théorème central limite, idées visuelles.
- https://github.com/jamovi/jamovi.git — jamovi (AGPL) : présentation du résultat d'un test (tableau, hypothèse alternative en clair, taille d'effet).

Références sans dépôt à cloner (notes seulement) :

- GeoGebra, calculateur de probabilités (geogebra.org/classic#probability) : aire coloriée qui suit les bornes, probabilité en direct. Propriétaire : regarder seulement.
- StatKey du manuel Lock5 (lock5stat.com/StatKey) : tests par simulation (rééchantillonnage, permutation). Idée pour un lot ultérieur, hors du cadrage validé.
- JASP (jasp-stats.org, AGPL) : comme jamovi, présentation des résultats de tests.
- Appli Probabilités des calculatrices NumWorks : déjà dans `extern/Upsilon/apps/probability` (CC BY-NC-SA), ce que les élèves connaissent en terminale.
