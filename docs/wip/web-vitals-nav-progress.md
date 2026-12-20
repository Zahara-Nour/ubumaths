# web-vitals-nav — temps des changements de page (`NAV`)

## Reprendre ici

_Mis à jour le 2026-12-20, après le merge de #4366._

- **État** : PR #4366 mergée ; migration `20261220161251_web_vitals_nav.sql` **appliquée en prod** (contrainte vérifiée : `NAV` accepté) ; le code qui envoie `NAV` part avec le prochain `pnpm deploy:prod`
- **Prochaine action** : après la mise en prod, attendre le relevé du 1er janvier (ou `gh workflow run web-vitals.yml` quelques jours après) et lire la colonne `NAV` ; puis verser le chantier (doc durable déjà dans `docs/systeme/` et `docs/pratiques/`, journal à archiver)
- **En attente de David** : `pnpm deploy:prod`, quand il le décide
- **Pièges** : une seule mesure `NAV` par visite (client) et par envoi (serveur) ; seuils à nous (1 s / 3 s) ; `NAV` un peu optimiste (changement lent interrompu par un changement d'onglet : perdu)
- **Worktree** : aucun (retiré par `pr:merger`)

## Décisions (David, 2026-12-20)

- Une mesure `NAV` par visite, tirée au hasard parmi les changements de page mesurés de la visite.
- Fin de la mesure : la nouvelle page montée avec ses données du serveur (`afterNavigate`, puis le rendu suivant).
- Seuils : bon ≤ 1 s, mauvais > 3 s.

## Journal

### 2026-12-20 — implémentation

- **Tests d'abord** : 12 rouges (collecteur, chronomètre), 5 (réception, relevé serveur, script), 2 en intégration (**rouges sans la migration** : la contrainte refuse `NAV`), 6 dans le navigateur (branchement).
- **Écart à la phase 0, assumé** : la phase 0 écrivait « fin = page visée » ; comparer la page visée à la page affichée aurait écarté toutes les **redirections**, alors que l'élève attend pendant ce temps. Le chronomètre ne compare plus les chemins : un nouveau départ remplace le précédent, une fin sans départ ne rend rien. La comparaison du chemin ne sert plus qu'à écarter un changement de la seule adresse (`?onglet=…`, `#ancre`).
- **Migration** `20261220161251_web_vitals_nav.sql` : élargit `web_vital_samples_metric_check` ; `database.ts` inchangé (`metric` est du texte).
- **Docs** : `core-web-vitals.md` (limite « page d'arrivée seule », décisions NAV), `surveillance-des-erreurs.md`, registre des traitements (« une seule mesure par visite »).
- Piège de test : en mode navigateur, `vi.advanceTimersToNextFrameAsync` n'existe pas ; `requestAnimationFrame` simulé par `setTimeout` et `performance.now` par `Date.now`.

### 2026-12-20 — revue et vérification

- **`code-reviewer` (Sonnet)** : rien de bloquant. Retenus : chronomètre effacé quand un départ est ignoré (`clear`, + 2 tests) ; doc : `NAV` un peu optimiste (changement lent pendant lequel l'élève change d'onglet : perdu), redirection vers la page de départ non comptée.
- **`security-auditor` (Opus)** : rien de bloquant ; accès inchangé, vérifié en prod en lecture seule (une policy admin, `anon` sans droit). Retenus : registre RGPD trop affirmatif → nuancé (lignes d'un même envoi reliables par qui lit la base : au plus quatre pages génériques par visite) ; serveur : **une mesure par indicateur et par envoi** (`keepValidSamples`, + 2 tests) ; commentaire `MAX_SAMPLES_PER_BATCH`. Noté, non bloquant : l'admin, qui lit déjà l'activité identifiée des élèves, pourrait rapprocher une visite d'un élève à l'heure près ; gain marginal (un temps de chargement).
- **À l'écran** (build de prod servi sur 5176, `sendBeacon` intercepté) : accueil → `/glossaire` → `/glossaire/abscisse`, onglet masqué → un envoi, une seule `NAV` (191 ms) sur `/(public)/glossaire/[slug]`, aucun chemin réel.
