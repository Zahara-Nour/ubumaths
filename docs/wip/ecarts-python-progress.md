# Lot d'écarts `python`

## Reprendre ici

_Mis à jour le 2026-12-18, ouverture du lot._

- **État** : lot pris (réservé par `pnpm ecarts lancer`), rien codé. Écarts : V265, V261, V262, V263, L169, L173, M71, M72, C57, C59, V286.
- **Prochaine action** : vérifier L173 (fuite possible de l'oracle par l'erreur d'un test caché), puis V286 (le prof voit les essais de ses élèves comme les siens) ; phase 0 de chaque bug visible avant de coder.
- **En attente de David** : rien pour l'instant.
- **Pièges en cours** : lot non « sans décision » : chaque bug visible commence par sa phase 0. Pas de chasse aux cas voisins.
- **Worktree / branche** : `../ubumaths-wt-ecarts-python` · `fix/ecarts-python`.

## Journal

### 2026-12-18

- Ouverture du lot. Lecture des onze lignes du registre.
- **L173 vérifié, vrai mais secondaire** : dans `runUnitTestBehavior` (runners.ts), `_chiphre_test_expected` vit dans l'espace où tourne le code de l'élève ; une fonction qui fait `raise Exception(repr(_chiphre_test_expected))` fait passer la valeur attendue d'un test caché par `error`, que `redactIfHidden` garde. Mais GET `/api/python-exercises/[id]` ne retire que `solution_code` : `validation_config`, tests cachés compris, part déjà dans la page de l'élève (la validation tourne dans son navigateur). Question de phase 0 posée à David : se contenter de boucher la fuite par `error`, ou traiter les tests cachés comme vraiment secrets (correction côté serveur, gros chantier).
- **V286 vérifié à la lecture** : `my-submissions` filtre par `exercise_id` seulement. Phase 0 posée : n'afficher sous « Mes tentatives précédentes » que les essais de la personne connectée.
