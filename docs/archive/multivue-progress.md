# Chantier `multivue` — diaporama En classe en 2 ou 3 versions

## Reprendre ici

_Mis à jour le 2026-12-10, après #3846._

- **État** : chantier CLOS, livré par #3846 (mergée, pas encore en prod) ; durable versé dans `docs/systeme/evaluations.md` (multivue) et `docs/systeme/questions.md` (`series-views.ts`) · **Prochaine action** : aucune · **En attente de David** : rien · **Pièges en cours** : aucun · **Worktree / branche** : aucun

## Origine

Idée 2 du chantier `inspiration` (`docs/wip/inspiration-progress.md`, section « Retenues ») ; phase 0
validée par David le 2026-12-10 : trois cases côte à côte, réglage nommé « Multivue : 1 / 2 / 3 ».

## Historique

### 2026-12-10 — PR 1 (unique)

- `src/lib/questions/series-views.ts` : `drawOtherViews` (même modèle, même variation, pas de
  doublon, graines tirées de celle de A ; carte de cours → aucune).
- `buildSeriesItems` : option `otherViews` ; `ClassroomItem.otherViews`. La page tire toujours 2
  autres versions en forme En classe : le réglage change pendant la série sans retirage.
- `classroomSettings.views` (1 par défaut) ; panneau : boutons 1 / 2 / 3.
- `ClassroomSeries` : cases A / B / C (projection, corrections, grilles de fin) ; question sans assez
  de versions = une fois, sans lettre.
- Vu à l'écran (Playwright, 1920 × 1080, Chromium) : 3 et 2 vues, fractions, demi-droite graduée,
  texte long, corrections, grille de fin avec carte de cours ; aucune erreur de console. Texte des
  cases d'abord trop petit (1,1) → 1,3 (3 vues) et 1,6 (2 vues) ; lettres déplacées contre leur
  carte (le message « En pause » les cachait).
- Revue (`code-reviewer`, Sonnet) : aucun bloquant. Corrigé : test du cas QCM (B et C en QCM
  sous une A en QCM) ; essais bornés à 10 générations par version (une question fixe en coûtait 50,
  même au réglage 1) ; commentaire faux sur `VIEW_FONT_SCALE`. Laissé, conforme à la phase 0 : une
  version B peut redonner l'énoncé d'une AUTRE question de la série ; avec 3 vues demandées et une
  seule autre version possible, la question est montrée une fois (pas en A/B).
