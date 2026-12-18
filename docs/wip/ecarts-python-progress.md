# Lot d'écarts `python`

## Reprendre ici

_Mis à jour le 2026-12-18, ouverture du lot._

- **État** : L173 (message neutre des tests cachés) et V286 (mes essais seulement) corrigés sur la branche, tests verts, pas encore de PR. Restent : V265, V261, V262, V263, L169, M71, M72, C57, C59, et les deux autres points de L173 (endpoints sans appelant, commentaire « 2 seconds »).
- **Prochaine action** : écarts sans question (C57, C59, M71, M72, L169, reste de L173) ; puis V261, V262, V263, V265 selon les réponses de phase 0.
- **En attente de David** : phase 0 de V261, V262, V263, V265 (posée le 2026-12-18).
- **Pièges en cours** : lot non « sans décision » : chaque bug visible commence par sa phase 0. Pas de chasse aux cas voisins.
- **Worktree / branche** : `../ubumaths-wt-ecarts-python` · `fix/ecarts-python`.

## Journal

### 2026-12-18

- Ouverture du lot. Lecture des onze lignes du registre.
- **L173 vérifié, vrai mais secondaire** : dans `runUnitTestBehavior` (runners.ts), `_chiphre_test_expected` vit dans l'espace où tourne le code de l'élève ; une fonction qui fait `raise Exception(repr(_chiphre_test_expected))` fait passer la valeur attendue d'un test caché par `error`, que `redactIfHidden` garde. Mais GET `/api/python-exercises/[id]` ne retire que `solution_code` : `validation_config`, tests cachés compris, part déjà dans la page de l'élève (la validation tourne dans son navigateur). Question de phase 0 posée à David : se contenter de boucher la fuite par `error`, ou traiter les tests cachés comme vraiment secrets (correction côté serveur, gros chantier).
- **V286 vérifié à la lecture** : `my-submissions` filtre par `exercise_id` seulement. Phase 0 posée : n'afficher sous « Mes tentatives précédentes » que les essais de la personne connectée.
- David valide (a) pour L173 (message neutre, tests cachés vraiment secrets = chantier à part) et « mes essais seulement » pour V286. Corrigés avec tests rouges puis verts (`my-submissions` server.test B9, `exercise-validation-real` L173).
- Piège : un exercice `unit_test` sans test visible est refusé par le worker (Zod), qui ne répond pas : la validation part en délai dépassé (10 s). Faux blocage rencontré en écrivant le test.
- Phase 0 posée pour V261, V262, V263, V265.
- C57, C59, M71, M72, L169 et les commentaires de L173 corrigés et poussés. M72 : la galerie API applique aussi `filterGalleryTemplates` (revue sécurité à faire avant la PR).
- L209 inscrit au registre (tests cachés vraiment secrets, chantier à part).
- **Phase 0 validée par David (2026-12-18)** : V261, la vérification charge elle-même les paquets importés ; V263, accents des messages de chargement et des deux messages de délai de `config.ts` ; V262, après 30 s Python est arrêté puis relancé, message « Ton programme tourne depuis plus de 30 secondes : il a été arrêté (boucle infinie ?) », variables du carnet perdues ; routes `/api/python-files/[id]/assign` et `/api/python-files/students` supprimées ; V265, option (b) copie enregistrée de l'élève, PR à part après la PR 1, question d'accès d'abord.
