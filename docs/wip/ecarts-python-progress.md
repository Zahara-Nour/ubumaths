# Lot d'écarts `python`

## Reprendre ici

_Mis à jour le 2026-12-18, après #4231._

- **État** : #4231 mergée (L173, V286, C57, C59, M71, M72, L169, V263, V261, V262 ; barrés au registre). Reste V265 seul, rien codé.
- **Prochaine action** : V265 en PR 2, nouveau worktree `../ubumaths-wt-ecarts-python` depuis `origin/main` (branche `fix/ecarts-python-v265`). Tests d'intégration rouges d'abord, puis migration additive, `pnpm db:types`, code ; revues `code-reviewer` + `security-auditor`.
- **Décisions de David (2026-12-18, « je te suis » sur mes trois recommandations)** : à l'ouverture d'un carnet assigné non verrouillé, l'élève obtient une copie enregistrée à lui (créée la 1re fois, retrouvée ensuite) ; personne ne gagne d'accès (l'élève crée déjà ses carnets, le prof lit déjà ceux de ses élèves, RLS inchangée) ; lien copie ↔ carnet d'origine dans une **colonne** de `python_notebooks` (migration additive, unicité élève + carnet d'origine) ; la copie **compte** dans la limite de 50 carnets (message clair si atteinte). Les checkpoints faits dans la copie s'enregistrent sous le carnet d'origine (suivi du prof, `python-notebook/[id]/results`).
- **En attente de David** : rien.
- **Pièges en cours** : unit_test sans test visible → le worker ne répond pas (Zod), délai de 10 s. Après suppression de routes : `FRESH=1 pnpm check:incremental`.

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
