# Chantier `outil-demi-circulaire`

## Reprendre ici

_Mis à jour le 2026-11-30, branche commitée, PR pas encore ouverte._

- **État** : 4 variations ajoutées (d8a1484c V4-V5, ebd55761 V6-V7), migration de contenu
  `20261130184459_questions_cm2_circulaire_fractions_contenu.sql` · **Prochaine action** : `git merge origin/main`, push, PR (aucune revue : contenu), merge, puis
  le push en prod de la migration par David (`pnpm db:migrate` depuis le dépôt principal) ·
  **En attente de David** : pousser la migration en prod · **Pièges en cours** : la base locale
  porte déjà la migration (`db:a-jour` depuis la branche) · **Worktree / branche** :
  `ubumaths-wt-outil-demi-circulaire-modeles` / `feat/demi-circulaire-modeles-fractions`.

## Phase 0 — modèles CM2-124 et CM2-158 avec les fractions (proposée le 2026-11-30)

Les variations en prod demandent de TROUVER la fraction : montrer les fractions y donnerait la réponse.
Elles restent telles quelles ; on ajoute des variations à la fin (seul ajout permis sur un publié).
Parts en dixièmes, légende simplifiée (1/2, 1/5, 3/10, 2/5), trois moyens de transport.

- `d8a1484c` « Lis le diagramme circulaire » (CM2-124) : V4 « Quel moyen concerne 3/10 des élèves ? »
  (case choix) ; V5 total de 20 à 50 élèves donné, « Combien d'élèves viennent à vélo ? » (2/5 de 30 → 12).
- `ebd55761` « Que dit le diagramme circulaire ? » (CM2-158) : V6 le moyen le plus utilisé, fractions de
  dénominateurs différents (2/5 contre 3/10, choix) ; V7 « Plus de la moitié des élèves viennent-ils en
  bus ? » (oui / non) d'après les fractions (3/10 + 1/5 = 1/2 → exactement la moitié possible ?).
- Question d'accès : aucune (contenu de deux modèles publiés, mêmes lecteurs).

David : « je te suis » (2026-11-30). V7 écrite « en bus ou en voiture » (deux fractions à ajouter,
comme l'exemple 1/5 + 3/10), et non « en bus » seul.

## Phase 0 — outil 44, fractions dans la légende (2026-11-30)

Proposée ce jour ; David : « je te suis » (les 4 recommandations).

1. La fraction s'écrit **dans la légende**, à côté du nom (comme les pourcentages) ; le numéro reste dans la part.
2. **Simplifiée** : 2 sur 10 → 1/5 (exemple de réussite du CM2 : 1/5, 3/10, 2/5).
3. **En étage** à l'écran et au PDF.
4. Modèles CM2-124 et CM2-158 **retouchés ensuite**, dans une PR séparée.

Sans question : part ÷ total exacte ; 35 % → 7/20 ; part nulle 0, un seul secteur 1 ; demi-disque
aussi ; description accessible = légende (« Orange 1/5 ») ; `étiquettes: fraction` refusé, le message
liste `fractions`.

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

### 2026-11-30 — modèles CM2-124 et CM2-158

- Export de la prod (`export-question-templates.ts`) dans `scripts/questions/cm2-circulaire-fractions/`,
  variations ajoutées à la fin, 16 specs (erreurs : numérateur seul, une seule part, plus grand
  numérateur, plus petit dénominateur). Corrigé : « 3/10 = 3/10 » et « 1 part(s) » évités.
- Sonde jetable : 3 000 tirages par modèle, 0 échec, 0 bloc en erreur, variations équilibrées.
- `migration-contenu.ts` (checkTemplate vert) ; `migrations-contenu-publie.test.ts` vert (595).
- Base locale = prod (md5 comparés), migration jouée par `db:a-jour` ; les 4 variations vues à
  l'écran (WebKit, aperçu admin du modèle, graine fixée) : légende et énoncé en étage, choix et saisie.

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

### 2026-11-30 — outil 44

- Phase 0 validée (4 recommandations). Worktree recréé.
- Code : `fractions` dans `STAT_CHART_LABELS` ; `exactShares` (scène, `Fraction` exacte) ;
  `SceneLegendItem.fraction` ; écran : `.stat-fraction` en étage + « 1/5 » en `sr-only` ; PDF :
  `$display(frac(1, 5))$`, lignes de légende à 10pt (à 4pt, les fractions se chevauchaient, vu sur
  le PDF compilé) ; exemple « Cocktail » au catalogue. Tests : `etiquettes-fractions.test.ts` (10
  rouges avant), un test navigateur. Vu à l'écran (WebKit iPhone, `/aide-ecriture/blocs/statistiques`)
  et PDF compilé par typst.ts dans Chromium (inline `frac` trop petit → `display`).
- Revue `code-reviewer` (Sonnet) : un mineur. `fromNumber` abandonnait au-delà de 4 décimales
  (`12,3456789 %` cassait le bloc). Corrigé : relecture exacte `Fraction.parse(String(v))`, repli sur
  les pourcentages si illisible ; test ajouté.
- #3466 : CI verte, mergée par `pr:merger` ; worktree et branche retirés.
