# Lot d'écarts `python`

## Reprendre ici

_Mis à jour le 2026-12-18, après #4238 (V265) et sa migration en prod._ Lot clos, journal archivé.

- **État** : lot `python` terminé. #4231 (dix écarts) et #4238 (V265) mergées ; migration `20261218113209_carnet_copie_eleve.sql` appliquée en prod par `db:migrate` ; V265 barré au registre. Aucun worktree.
- **Prochaine action** : rien dans ce lot. Le code de V265 part en prod au prochain `pnpm deploy:prod` (décision de David) ; à vérifier alors sur un vrai carnet assigné non verrouillé. Lot clos : verser le durable (fait dans `docs/systeme/python/README.md`) et archiver ce journal.
- **En attente de David** : rien.
- **Pièges** : un `load` de page tourne au survol d'un lien (préchargement « hover ») : jamais d'écriture dedans. Hors lot inscrits : L209 (tests cachés vraiment secrets), L210, V316 (« Non enregistré » dès l'ouverture).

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
- V263, routes supprimées, V261 (paquets chargés avant la validation, délai suspendu pendant le chargement), V262 (worker arrêté et relancé au délai) faits. Vu dans Chrome (port 5177) : « Téléchargement de Python… » ; boucle infinie arrêtée avec le message, puis `print` qui répond.
- Revue sécurité : rien de bloquant ; M1 noté dans L209, F1 inscrit en L210, F3 (schémas Zod sans usage) retiré. Revue de code : file du carnet après relance, exécution coupée par une validation bloquée, faux positifs de L169 sur appel imbriqué, double relance de la case Python (`onStuck` retiré), test réel V262 rendu autonome : corrigés. Message d'arrêt complété : « Python a redémarré : les variables précédentes sont effacées. »
- #4231 mergée. Décisions V265 consignées dans « Reprendre ici ».
- V265 (PR 2) : tests d'intégration rouges sans la migration (7/8, colonne absente), verts avec (8/8) ; tests de la page (serveur) et du store rouges puis verts. Vu à l'écran (base locale, port 5177) : redirection vers la copie, enregistrement, vérification « Réussi » gardée à la réouverture, « 01 Élève : 3 essais » dans les résultats du prof, message des 50 carnets. Corrigé en route : dates du carnet dans la copie (la route PUT les exige), message des 50 carnets mis en forme comme les autres bandeaux. V316 inscrit (« Non enregistré » dès l'ouverture, hors lot).
- Revues V265. code-reviewer : (1) la copie était créée dans le `load`, qui tourne au survol d'un lien (préchargement « hover » de `app.html`) → création déplacée dans `POST /api/python-notebooks/[id]/student-copy`, appelé par la page ; vu à l'écran : survol = 0 copie, clic = 1 copie, réouverture = la même ; (2) `/present` du carnet d'origine → renvoi vers celui de la copie (la présentation n'enregistre ni ne lit les vérifications, `previewMode`) ; (5) plusieurs assignations : lecture seule dès qu'une l'est ; (8) limite atteinte entre comptage et insertion → `limit`. Limites voulues (copie figée, modifiable après perte d'accès, consigne réécrivable) écrites dans la doc. security-auditor : rien de bloquant ; suppression par le prof testée sous sa session ; nuance d'accès posée à David (copie gardée après perte d'accès) ; policy restrictive sur `source_notebook_id` non retenue (aucun gain, l'élève ne vise que ses propres vérifications).
- **David valide (2026-12-18) mes trois recommandations** : (1) l'élève garde sa copie quand il perd l'accès au carnet (assignation retirée, classe quittée, carnet supprimé) : c'est son travail, le contenu du prof il l'a déjà vu ; (2) assignation passée en lecture seule après coup : la copie reste modifiable (figer des copies = chantier « rendu » à part) ; (3) plusieurs assignations du même carnet : lecture seule dès qu'une l'est.
- #4238 mergée (CI verte). `db:migrate` lancé depuis `main` (seule migration en attente : celle de V265), inscrite en prod (`supabase migration list`) ; MCP Supabase lecture non autorisé (jeton absent), pas de lecture du schéma en prod. V265 barré.
