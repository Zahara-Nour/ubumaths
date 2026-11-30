# Chantier `outil-demi-circulaire`

## Reprendre ici

_Mis à jour le 2026-11-30, ouverture._

- **État** : lot réservé (outil 88), phase 0 envoyée à David · **Prochaine action** : coder après sa
  réponse (tests rouges d'abord) · **En attente de David** : réponse à la phase 0 ci-dessous ·
  **Pièges en cours** : aucun · **Worktree / branche** : `ubumaths-wt-outil-demi-circulaire`,
  `feat/outil-demi-circulaire`.

## Phase 0 — outil 88, diagramme semi-circulaire (2026-11-30)

« Phase 0 validée le 2026-11-29 » (journal `idees-2de-statistiques`) = ajout de l'outil à la liste,
pas son comportement : proposé ici.

- Syntaxe : option `forme: demi-disque` du bloc ` ```circulaire ` (défaut `disque`).
- Nominal : `Bus = 14`, `Vélo = 6`, `Marche = 10` → demi-disque, diamètre en bas, secteurs de gauche à
  droite par-dessus ; angles = part × 180° (84°, 36°, 60°) ; `étiquettes:` inchangé.
- Limite : un seul secteur = tout le demi-disque ; pourcentages (total 100 %) acceptés comme aujourd'hui.
- Erreur : `forme: triangle` refusé (« forme : disque ou demi-disque ») ; `forme:` sur un autre bloc refusé.
- PDF et description accessible (« diagramme semi-circulaire ») suivent.

## Historique

### 2026-11-30 — ouverture

- Lot pris par `pnpm outils lancer` ; worktree prêt. Phase 0 envoyée.
