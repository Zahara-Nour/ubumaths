# Chantier `outil-demi-circulaire`

## Reprendre ici

_Mis à jour le 2026-11-30, après le commit de l’outil 88 (avant PR)._

- **État** : outil 88 codé (83f59fa893), tests verts, rendu vu à l'écran (WebKit) · **Prochaine
  action** : revue `code-reviewer` (lancée, la relancer si perdue au /clear), puis PR et `pnpm pr:merger` · **En attente de David** : rien ·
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
- David valide (`forme: demi-disque`, diamètre en bas, gauche → droite).
- Code : option `forme:` (parseur, `spec.pieShape`), scène de 270° à 450° (`PieScene.half`,
  `spreadHalfOutsideMarkers`), viewBox coupé sous le diamètre, nom « Diagramme semi-circulaire »,
  fiche du catalogue (réglage + exemple). Tests : `demi-disque.test.ts` (15, rouges avant), un test
  navigateur dans `StatChart.svelte.test.ts`. Vu à l'écran sur `/aide-ecriture/blocs/statistiques`.
- Garde de doc au pre-push : `statistiques.md` (calcul seul) et `utilitaires-et-demos.md` (pages) inchangées, dit dans le commit.
