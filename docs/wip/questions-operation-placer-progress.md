# Modèles « Place les nombres, puis calcule » (outil 119)

## Reprendre ici

_Mis à jour le 2026-12-10, après #3841._

- **État** : 8 brouillons en prod, rangés et tagués (#3841, `db:migrate` fait, vérifié en
  base) · **Prochaine action** : lire les verdicts de David (`question_template_reviews`), puis
  `publier-lot.ts --dir scripts/questions/operation-placer` en simulation, publication lancée par
  David · **En attente de David** : la relecture dans `/dev/modeles?titre=Place les nombres` ·
  **Pièges en cours** : V280 (réponse en LaTeX brut dans la carte de correction, hors lot) ·
  **Worktree / branche** : aucun (retiré au merge)

## But

L'outil 119 (` ```operation ` avec `placer: oui`, #3838) fait placer les nombres à l'élève avant
de calculer. Aucun modèle ne s'en servait : ce lot en écrit un par niveau et par opération, rangés
à côté des « Pose et calcule » (même sous-notion, même point).

## Phase 0 (validée par David le 2026-12-10 : « je valide »)

| Modèle                       | Point   | Variations                                            |
| ---------------------------- | ------- | ----------------------------------------------------- |
| CE1 addition                 | CE1-022 | 345 + 27 ; 408 + 6 ; 125 + 46 + 8                     |
| CE1 soustraction             | CE1-100 | 345 − 27 ; 582 − 9 ; 604 − 38                         |
| CE2 addition                 | CE2-016 | 1 245 + 87 ; 3 062 + 415 ; 1 245 + 387 + 56           |
| CE2 soustraction             | CE2-090 | 1 245 − 87 ; 2 031 − 456 ; 5 004 − 38                 |
| CM1 addition de décimaux     | CM1-050 | 125,4 + 3,75 ; 25,06 + 7,3 ; 47 + 3,85                |
| CM1 soustraction de décimaux | CM1-165 | 125,4 − 3,75 ; 25,06 − 7,3 ; 47 − 3,85                |
| 6e addition de décimaux      | 6-114   | celles du CM1, puis 12,345 + 6,7 et 15,8 + 4,25 + 0,7 |
| 6e soustraction de décimaux  | 6-198   | celles du CM1, puis 12,345 − 6,7 et 30 − 4,85         |

Décisions : **P1** 8 modèles neufs (pas de retouche des « Pose et calcule » publiés : l'outil
n'est pas en prod) ; **P2** CE1 compris ; **P3** soustraction par cassage, un seul modèle par
niveau ; **P4** niveau 2 ; **P5** plages telles quelles.

Question d'accès de la migration (nœud + tags) : personne ne lit rien de neuf (brouillons ; la
migration ne fait que ranger et taguer).

## Historique

- 2026-12-10 — phase 0 validée ; lot écrit (`docs/wip/questions/lot-operation-placer.py`).
  Titres de 6e distingués (« jusqu’aux millièmes ») : même titre et même niveau que le CM1 refusés
  par `create-questions`. Zéros au milieu (604, 5 004) construits par variables (`a1`, `a3`) :
  la condition `mod(…) == 0` sur un tirage large faisait échouer 31 tirages sur 150.
  `create-questions` en simulation vert (100 specs : juste, mal placé, résultat faux, virgule
  oubliée). `sonde-operations.ts` signale désormais un bloc `placer: oui` dont les nombres
  arrivent déjà bien placés (témoin `41 + 19` signalé) ; lot : 0 problème sur 300 tirages.
  Base locale : 8 brouillons créés (copie du dossier, ids locaux non commités), joués dans
  l'aperçu admin : CM1 215,4 + 9,01 placé et calculé avec la virgule → juste ; CE2 1 962 + 71
  laissé mal placé, résultat juste → faux ; correction (opération résolue, égalité) vue au verso.
  Vu en jouant : « Ta réponse : » écrit le LaTeX brut (`224{,}41`, et `\text{(nombre mal placé)}` en clair), déjà vrai pour une multiplication décimale publiée → écart **V280**, hors lot.
- 2026-12-10 — #3839 mergée (fichiers du lot) ; worktree retiré.
- 2026-12-10 — `deploy:prod` fait par David (outil 119 en prod) ; brouillons créés en prod par
  David ; migration `20261210123931_questions_operation_placer_rangement_tags.sql` générée,
  test d'intégration vert, rouge sans elle (4 échecs), `security-auditor` : non bloquant.
- 2026-12-10 — #3841 mergée, `db:migrate` fait (seule migration en attente), 8 modèles rangés et tagués vérifiés en prod ; relecture demandée à David.
- 2026-12-10 — V280 corrigé (#3844, mergée) : « Ta réponse » d'une opération posée rendue en formule ; à livrer par le prochain `deploy:prod`.
