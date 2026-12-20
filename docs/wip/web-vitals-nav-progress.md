# web-vitals-nav — temps des changements de page (`NAV`)

## Reprendre ici

_Mis à jour le 2026-12-20, ouverture du chantier._

- **État** : phase 0 validée (journal `amelioration-progress.md`, section « Temps des changements de page (`NAV`) ») ; tests d'abord en cours
- **Prochaine action** : tests rouges → migration → collecte → réception → relevé → doc → revue → PR
- **En attente de David** : rien
- **Pièges** : une seule mesure `NAV` par visite, tirée au hasard (Q2 b) : jamais plusieurs, sinon le parcours d'une visite se lit dans la table ; seuils à nous (1 s / 3 s), pas de Google
- **Worktree** : `../ubumaths-wt-web-vitals-nav`, branche `perf/web-vitals-nav`

## Décisions (David, 2026-12-20)

- Une mesure `NAV` par visite, tirée au hasard parmi les changements de page mesurés de la visite.
- Fin de la mesure : la nouvelle page montée avec ses données du serveur (`afterNavigate`, puis le rendu suivant).
- Seuils : bon ≤ 1 s, mauvais > 3 s.

## Journal
