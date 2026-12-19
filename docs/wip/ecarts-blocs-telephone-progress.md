---
title: Lot d'écarts blocs-telephone (V284, V288)
date: 2026-12-19
status: phase 0 posée, en attente de David
---

# Lot `blocs-telephone`

## Reprendre ici

- **État** : V288 et V284 corrigés, revue `code-reviewer` appliquée ; PR ouverte, CI surveillée.
- **Prochaine action** : `pnpm pr:merger <n>` ; après le
  merge, `pnpm db:migrate` depuis le dépôt principal (migration de contenu
  `20261219180256_questions_6_fractions_telephone_contenu.sql`), puis clore le lot.
- **En attente de David** : rien.
- **Pièges** : la migration est GÉNÉRÉE (`scripts/questions/migration-contenu.ts`), ne pas
  l'éditer ; la régénérer si les JSON changent.
- **Worktree** : `../ubumaths-wt-ecarts-blocs-telephone`, branche `fix/ecarts-blocs-telephone`,
  serveur de dev sur 5177.

## Écarts

- **V284** : graduations à moins de 20 px sur téléphone dans « Placer une fraction sur une
  demi-droite graduée en 1/d » (0a21fe2f, `d` jusqu'à 10 et `u = min(3, floor(30/d))` : jusqu'à
  30 graduations) et « Placer une fraction en passant par une fraction égale » (5f9ba34d,
  `D = k·d` jusqu'à 12). L'avertissement `phoneGapWarning` (`number-line-render.ts`) le signale au
  prof ; les boutons ◀ ▶ restent utilisables.
- **V288** : `frequences-cumulees` à 375 px, dernière graduation de l'axe des abscisses coupée à
  droite (« 80 » de 7a56029d).

## Phase 0

Réponses de David, 2026-12-19 : « je te suis » aux deux propositions.

- **V284** : raccourcir la droite quand le dénominateur est grand. Proposé : 0 → 3 pour
  d ≤ 4, 0 → 2 pour d = 5 ou 6, 0 → 1 pour d ≥ 7. **Mesuré ensuite** (`minGraduationGap`, 320 px) :
  d = 6 sur 0 → 2 donne 19 px, sous le seuil de 20 → 0 → 1 dès d = 6 ; douzièmes (19 px même sur
  0 → 1) retirés de 5f9ba34d. Signalé à David.
- **V288** : la cause n'était pas la marge droite : `min-width: 300px` du SVG dans 260 px de place
  (`/dev/modeles`, iPhone SE) → défilement de côté, « 100 » caché. Question reposée, **choix A** :
  redessiner à la largeur disponible, texte à sa taille, plus de défilement.

## Fait

- **V288** : `fitClassFrame` (`stat-chart-fit.ts`), branché dans `StatChart.svelte` pour le seul
  polygone des fréquences cumulées (autres genres inchangés : pas de chasse aux cas voisins).
  Plancher 240 px. Tests `fit-frequences-cumulees.test.ts` (calcul) et
  `StatChart-frequences-cumulees-telephone.svelte.test.ts` (rendu, rouge sans la correction).
  Vu à l'écran (WebKit, iPhone SE) : polygone entier, « 100 » dans le cadre.
- **V284** : `scripts/questions/6-fractions-telephone/` (instantané de prod commité, puis retouche),
  migration de contenu générée, `migrations-contenu-publie.test.ts` vert. Tous les tirages
  possibles vérifiés ≥ 20 px (table des écarts × plages de variables). Vu dans `/dev/modeles`
  après `pnpm db:a-jour`.

## Revue (code-reviewer, Sonnet)

- Important, corrigé : avec une étiquette sur deux, la dernière borne pouvait sauter (11 classes) ;
  `labelled` remplace `labelStride` (première et dernière toujours écrites), test rouge puis vert.
- Mineur, corrigé : description de 0a21fe2f (« de 0 à 3 ») ; migration régénérée
  (`20261219180256`), base locale ramenée par le rollback de l'ancienne puis rejouée.
- Mineur, gardé : marge droite du polygone élargie de quelques px quand la dernière borne a 4
  caractères ou plus, même sans manque de place (voulu : l'étiquette tient).
