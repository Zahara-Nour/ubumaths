---
title: Écarts, lot editeur-apercu (E101) — journal
date: 2026-12-06
status: phase 0 posée, en attente de David
---

## Reprendre ici

_Mis à jour le 2026-12-06, avant la première PR._

- **État** : E101 vérifié dans le code (cause trouvée, ci-dessous) ; phase 0 posée à David · **Prochaine action** : réponse de David → test rouge (aperçu qui suit la bonne réponse), correctif dans `buildTemplate`, PR · **En attente de David** : la phase 0 ci-dessous · **Pièges en cours** : aucun · **Worktree / branche** : `../ubumaths-wt-ecarts-editeur-apercu`, `fix/ecarts-editeur-apercu`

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
