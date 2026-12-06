---
title: Écarts, lot editeur-apercu (E101) — journal
date: 2026-12-06
status: PR ouverte
---

## Reprendre ici

_Mis à jour le 2026-12-06, PR ouverte._

- **État** : E101 corrigé sur la branche (phase 0 validée par David le 2026-12-06), PR ouverte · **Prochaine action** : merge, puis clore le lot (E101 barré au registre, « fait (#PR) » dans `ecarts-lots.md`, journal archivé) · **En attente de David** : rien · **Pièges en cours** : aucun · **Worktree / branche** : `../ubumaths-wt-ecarts-editeur-apercu`, `fix/ecarts-editeur-apercu`

---

## E101 — vérification dans le code (2026-12-06)

Cause confirmée par lecture :

- `buildTemplate` (`src/lib/components/QuestionTemplateForm.svelte`) recopie `variation.blanks` tel quel (le même objet réactif). Il ne lit que la liste et sa longueur, jamais `expectedAnswer` de chaque case.
- `previewTemplate = $derived(buildTemplate())` ne dépend donc pas de la bonne réponse : changer une bonne réponse seule ne le recalcule pas.
- `QuestionPreview` régénère sur `void template` (la référence seule) : rien ne bouge.
- Une frappe dans l'énoncé, elle, recalcule tout : c'est ce qui masque le bug sur une machine rapide.

Correctif envisagé : `buildTemplate` prend une copie profonde des cases (`$state.snapshot(variation.blanks)`), qui lit chaque champ (l'aperçu suit toute modification d'une case) et rend un objet neuf à chaque fois. La même copie part à l'enregistrement (données simples, pas d'objet réactif).

## Phase 0 (posée le 2026-12-06)

- **Nominal** : cocher « Choix C : bonne réponse » (A déjà cochée, plusieurs bonnes réponses) → l'aperçu se régénère aussitôt ; cocher A et C puis Valider → « Juste ».
- **Case ordinaire** : taper `5` au lieu de `4` dans la bonne réponse d'une case → l'aperçu corrige aussitôt avec `5`.
- **Limite** : l'aperçu se régénère à chaque frappe dans la bonne réponse (comme aujourd'hui à chaque frappe dans l'énoncé) ; ce que l'élève avait coché dans l'aperçu est effacé.
- **Erreur** : aucune nouvelle.

Phase 0 validée par David le 2026-12-06 (« je valide »).

## Correctif (2026-12-06)

- `buildTemplate` : `blanks: $state.snapshot(variation.blanks)`. Doc `docs/systeme/questions.md` (ligne `QuestionPreview`) mise à jour.
- Test `src/lib/components/__tests__/QuestionTemplateForm-apercu-bonne-reponse.svelte.test.ts` : rouge sans le correctif (« Faux » au lieu de « Juste »), vert avec. Piège : l'aperçu se charge en différé ; un clic avant son montage rend le test vert à tort, donc on attend que la question soit affichée.
- Vérifications à l'écran #1816 #1822 (`pnpm test:verifs … --project=ordi-chrome -g 1816`) : 4 vertes.
- Revue `code-reviewer` (Sonnet) : aucun finding bloquant.
