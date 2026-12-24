---
title: Écarts, lot questions-3 — journal
date: 2026-12-24
status: clos (#4556)
---

## Reprendre ici

_Mis à jour le 2026-12-24._

- **État** : lot clos, L211 corrigé (#4556 mergée). Restes inscrits au registre : L253, L254.
- **Prochaine action** : aucune.
- **En attente de David** : rien (lot sans décision).
- **Pièges** : aucun.
- **Worktree** : retiré.

---

## L211 (2026-12-24)

- Vrai : sur exception imprévue, `POST /api/questions/generate/[id]` rend 200 et le message brut.
- Seul client : l'aperçu admin (`questions/[id]/preview`), qui lit `errors` quel que soit le code :
  il affiche « Internal server error », sans le détail. Le détail reste dans le journal du serveur.
- Correctif : 500, corps fixe, comme L167. Test dans `generate.test.ts`.

## Revues (2026-12-24)

- `code-reviewer` : rien à signaler. `security-auditor` : rien d'introduit, rien de bloquant.
- Deux défauts préexistants, hors lot, inscrits au registre : le 404 rendu sur toute erreur de
  lecture du modèle, et le message d'un vrai bug du générateur rendu en 400.
