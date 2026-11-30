# Chantier `outil-demi-circulaire`

## Reprendre ici

_Mis à jour le 2026-11-30, après #3461._

- **État** : outil 88 livré (#3461, mergée ; `forme: demi-disque`). Le lot a gagné l'outil 44
  (`étiquettes: fractions`, CM2-124, CM2-158) quand le tableau des lots a été réécrit le 2026-11-30 ·
  **Prochaine action** : outil 44 — vérifier qu'il manque encore, phase 0 à David (rien de codé) ·
  **En attente de David** : rien · **Pièges en cours** : 44 touche `STAT_CHART_LABELS`, comme le lot
  `barres-echelles` : `merge origin/main` avant la PR · **Worktree / branche** : à recréer
  (`ubumaths-wt-outil-demi-circulaire`, `feat/outil-demi-circulaire-44`), l'ancien est retiré.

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
- David valide (`forme: demi-disque`, diamètre en bas, gauche → droite).
- Code : option `forme:` (parseur, `spec.pieShape`), scène de 270° à 450° (`PieScene.half`,
  `spreadHalfOutsideMarkers`), viewBox coupé sous le diamètre, nom « Diagramme semi-circulaire »,
  fiche du catalogue (réglage + exemple). Tests : `demi-disque.test.ts` (15, rouges avant), un test
  navigateur dans `StatChart.svelte.test.ts`. Vu à l'écran sur `/aide-ecriture/blocs/statistiques`.
- Garde de doc au pre-push : `statistiques.md` (calcul seul) et `utilitaires-et-demos.md` (pages) inchangées, dit dans le commit.
- Revue `code-reviewer` : un mineur (commentaire déplacé), corrigé. CI : contrôle SECURITY DEFINER
  rouge par panne Docker de la CI (base pas démarrée), relancé, vert. #3461 mergée.
